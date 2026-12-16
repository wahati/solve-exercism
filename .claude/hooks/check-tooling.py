#!/usr/bin/env python3
# ============================================================
# 檔案：check-tooling.py
# 功能：SessionStart hook（project 層級，matcher: startup|resume|clear）。做兩件事：
#   1. 環境：把 ~/.dotnet 放到 PATH 最前面並設定 DOTNET_ROOT（寫進 $CLAUDE_ENV_FILE，只影響這個 session 的 Bash），
#      讓 `dotnet` 用的是從 Microsoft 安裝的 SDK 11.0，而不是 apt 的 10.0。
#   2. 版本檢查：比對本機與最新版，有新版就用 additionalContext 提醒 Claude 轉告使用者。
#        - Exercism CLI：本機 `exercism version` vs GitHub releases/latest
#        - .NET SDK：    本機 ~/.dotnet 內 channel 的最新 SDK vs Microsoft releases-index.json
#      只提醒，不自動更新（更新要先問使用者）。一切都是最新、也沒有缺少時，這個 hook 不輸出任何東西。
#
# 所有連結、更新指令都在 .claude/tooling.json（唯一來源）；要改連結或 channel 改那個檔，不要改這裡。
# 快取：遠端查詢結果存在 tooling.json 的 check.cache_file，24 小時內不重查（本機版本每次都重新讀，所以更新完提醒會立刻消失）。
# 安全：網路失敗、逾時、任何例外一律靜默 exit 0，hook 壞掉不能卡住 session。
# 手動試跑：echo '{"source":"startup"}' | CLAUDE_PROJECT_DIR=<dir> python3 check-tooling.py
#           加 --force 忽略快取：python3 check-tooling.py --force < /dev/null
# ============================================================
import json
import os
import re
import subprocess
import sys
import time
import urllib.request


def expand(p):
    return os.path.expanduser(p)


def load_config():
    root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
    with open(os.path.join(root, ".claude", "tooling.json"), encoding="utf-8") as f:
        return json.load(f)


def parse_version(text):
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", text or "")
    return tuple(int(x) for x in m.groups()) if m else None


def fmt(v):
    return ".".join(str(x) for x in v) if v else "未安裝"


def fetch_json(url, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": "solve-exercism-tooling-check"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def export_env(cfg):
    """把 ~/.dotnet 加進這個 session 的 Bash 環境。CLAUDE_ENV_FILE 只在 SessionStart 提供。"""
    env_file = os.environ.get("CLAUDE_ENV_FILE")
    if not env_file:
        return
    dn = cfg["dotnet_sdk"]
    root = expand(dn["install_dir"])
    prepend = ":".join(expand(p) for p in dn["env"]["PATH_prepend"])
    with open(env_file, "a", encoding="utf-8") as f:
        f.write('export DOTNET_ROOT="{}"\n'.format(root))
        f.write('export PATH="{}:$PATH"\n'.format(prepend))


def local_exercism(cfg):
    try:
        r = subprocess.run(cfg["exercism_cli"]["version_command"], capture_output=True, text=True, timeout=5)
        return parse_version(r.stdout)
    except (OSError, subprocess.SubprocessError):
        return None


def local_dotnet(cfg):
    """~/.dotnet 內屬於設定 channel（例如 11.0）的最高 SDK 版本。"""
    dn = cfg["dotnet_sdk"]
    exe = os.path.join(expand(dn["install_dir"]), "dotnet")
    try:
        r = subprocess.run([exe, "--list-sdks"], capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    found = [parse_version(l) for l in r.stdout.splitlines() if l.startswith(dn["channel"] + ".")]
    found = [v for v in found if v]
    return max(found) if found else None


def remote_versions(cfg, force):
    """回傳 {'exercism': tuple|None, 'dotnet': tuple|None, 'newest_channel': str|None}；快取未過期就直接用快取。"""
    chk = cfg["check"]
    cache_path = expand(chk["cache_file"])
    ttl = chk["cache_ttl_hours"] * 3600
    if not force:
        try:
            with open(cache_path, encoding="utf-8") as f:
                c = json.load(f)
            if time.time() - c["checked_at"] < ttl:
                return {"exercism": tuple(c["exercism"]) if c.get("exercism") else None,
                        "dotnet": tuple(c["dotnet"]) if c.get("dotnet") else None,
                        "newest_channel": c.get("newest_channel")}
        except (OSError, ValueError, KeyError):
            pass
    timeout = chk["network_timeout_seconds"]
    out = {"exercism": None, "dotnet": None, "newest_channel": None}
    try:
        out["exercism"] = parse_version(fetch_json(cfg["exercism_cli"]["latest_release_api"], timeout).get("tag_name"))
    except Exception:
        pass
    try:
        index = fetch_json(cfg["dotnet_sdk"]["releases_index"], timeout)["releases-index"]
        chan = cfg["dotnet_sdk"]["channel"]
        for r in index:
            if r["channel-version"] == chan:
                out["dotnet"] = parse_version(r.get("latest-sdk"))
        # 只算正式支援中的 channel；preview / go-live（正式版前的測試版）不算「有新版」，否則每年會提前提醒好幾個月
        released = [r["channel-version"] for r in index if r.get("support-phase") in ("active", "maintenance")]
        if released:
            out["newest_channel"] = max(released, key=lambda s: tuple(int(x) for x in s.split(".")))
    except Exception:
        pass
    if out["exercism"] or out["dotnet"]:  # 兩個都失敗（例如離線）就不寫快取，下次再試
        try:
            os.makedirs(os.path.dirname(cache_path), exist_ok=True)
            with open(cache_path, "w", encoding="utf-8") as f:
                json.dump({"checked_at": time.time(),
                           "exercism": list(out["exercism"]) if out["exercism"] else None,
                           "dotnet": list(out["dotnet"]) if out["dotnet"] else None,
                           "newest_channel": out["newest_channel"]}, f)
        except OSError:
            pass
    return out


def build_message(cfg, force):
    ex, dn = cfg["exercism_cli"], cfg["dotnet_sdk"]
    local_ex, local_dn = local_exercism(cfg), local_dotnet(cfg)
    remote = remote_versions(cfg, force)
    issues = []
    if local_ex is None:
        issues.append("Exercism CLI 未安裝（{}）。安裝步驟見 .claude/tooling.json 的 exercism_cli.update_steps，release 來源：{}".format(ex["binary"], ex["releases_page"]))
    elif remote["exercism"] and remote["exercism"] > local_ex:
        issues.append("Exercism CLI 有新版：本機 {} → 最新 {}（{}）".format(fmt(local_ex), fmt(remote["exercism"]), ex["releases_page"]))
    if local_dn is None:
        issues.append(".NET SDK {} 未安裝在 {}。C# track 需要這個版本；安裝步驟見 .claude/tooling.json 的 dotnet_sdk.update_steps".format(dn["channel"], dn["install_dir"]))
    elif remote["dotnet"] and remote["dotnet"] > local_dn:
        issues.append(".NET SDK {} 有新版：本機 {} → 最新 {}（{}）。這個 SDK 是從 Microsoft 安裝、不是 apt，apt 不會更新它".format(
            dn["channel"], fmt(local_dn), fmt(remote["dotnet"]), dn["download_page"]))
    nc = remote.get("newest_channel")
    if nc and tuple(int(x) for x in nc.split(".")) > tuple(int(x) for x in dn["channel"].split(".")):
        issues.append("Microsoft 已出現更新的 .NET channel {}（目前使用 {}）。不用急著升級；先看 C# track 要求的最低版本是否改變：{}".format(
            nc, dn["channel"], cfg["csharp_track"]["installation_doc"]))
    if not issues:
        return None
    return ("[check-tooling hook] 工具版本檢查結果：\n- " + "\n- ".join(issues) +
            "\n請用繁體中文簡短告訴使用者這些項目。不要自動更新：先問使用者要不要更新，同意後再照 .claude/tooling.json 內的 update_steps 執行"
            "（下載到全新的空目錄、exercism 要先驗 SHA256）。使用者沒有要求處理時，不要打斷他正在做的題目。")


def main():
    force = "--force" in sys.argv
    cfg = load_config()
    export_env(cfg)
    msg = build_message(cfg, force)
    if msg:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}},
                         ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # hook 壞掉不能卡住 session
        print("check-tooling: {}".format(exc), file=sys.stderr)
    sys.exit(0)
