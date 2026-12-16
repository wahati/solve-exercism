# ============================================================
# 檔案：exercise_common.py
# 功能：共用模組（不是可執行的 script）。給 logctl.py、finish.py、log-conversation.py 共用，避免各自重寫：
#       - 專案路徑、track、狀態檔位置
#       - 找「題目資料夾」csharp/<slug>/（判斷依據：裡面有 .exercism/config.json）
#       - 讀 solution 檔案清單（.exercism/config.json 的 files.solution）
#       - 狀態檔 ~/.cache/solve-exercism-log-state.json（以 session_id 為 key）的讀寫
#       - 執行 dotnet / exercism 時要用的環境變數（~/.dotnet 放在 PATH 最前面，路徑來自 .claude/tooling.json）
# 狀態檔欄位：
#   armed   目前記錄到哪個題目資料夾（絕對路徑）；None / 不存在 = 關閉
#   submit  True = 這一輪是 /checkmate，Stop hook 要附上 solution 快照；用完由 Stop hook 清掉
#   uuid / path / start / answered   Stop hook 自己的去重資訊
# ============================================================
import glob
import json
import os
import re
import subprocess
import tempfile

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TRACK = "csharp"
STATE_FILE = os.path.expanduser("~/.cache/solve-exercism-log-state.json")
# 新下載題目的 README 翻譯待驗收狀態（{session_id: {"dir": 題目資料夾, "blocks": 已擋次數}}）：
# unskip-after-download.py 寫入，check-translation.py（Stop hook）驗收後清掉。
SETUP_STATE_FILE = os.path.expanduser("~/.cache/solve-exercism-setup-state.json")


def load_state():
    try:
        with open(STATE_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}


def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f)


def is_exercise(folder):
    return os.path.isfile(os.path.join(folder, ".exercism", "config.json"))


def exercise_config(folder):
    try:
        with open(os.path.join(folder, ".exercism", "config.json"), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def solution_files(folder):
    """題目 config 裡標示的 solution 檔（絕對路徑，只回傳實際存在的）。"""
    names = (exercise_config(folder).get("files") or {}).get("solution") or []
    return [p for p in (os.path.join(folder, n) for n in names) if os.path.isfile(p)]


def pick_exercise(arg):
    """回傳 (資料夾, 錯誤訊息)。arg 可以是 <slug> 或 csharp/<slug>；空的就選 solution 最近被修改過的題目。"""
    arg = (arg or "").strip().strip("/")
    if arg.startswith(TRACK + "/"):
        arg = arg[len(TRACK) + 1:]
    if arg:
        folder = os.path.join(PROJECT_DIR, TRACK, arg)
        if is_exercise(folder):
            return folder, None
        have = sorted(os.path.basename(d) for d in glob.glob(os.path.join(PROJECT_DIR, TRACK, "*")) if is_exercise(d))
        return None, "找不到題目「{}」（現有：{}）".format(arg, ", ".join(have) or "沒有任何已下載的題目")
    best, best_mtime = None, -1.0
    for d in glob.glob(os.path.join(PROJECT_DIR, TRACK, "*")):
        if not is_exercise(d):
            continue
        files = solution_files(d)
        mtime = max((os.path.getmtime(p) for p in files), default=0.0)
        if mtime > best_mtime:
            best, best_mtime = d, mtime
    if best is None:
        return None, "專案裡找不到任何已下載的題目（{}/<slug>/.exercism/config.json）".format(TRACK)
    return best, None


def tool_env():
    """執行 dotnet / exercism 用的環境：把 ~/.dotnet 與 ~/.local/bin 放到 PATH 最前面（SessionStart hook 只管 Claude 的 Bash，
    inline shell 與 hook 子行程不一定繼承，所以這裡自己補）。"""
    install_dir = "~/.dotnet"
    try:
        with open(os.path.join(PROJECT_DIR, ".claude", "tooling.json"), encoding="utf-8") as f:
            install_dir = json.load(f)["dotnet_sdk"]["install_dir"]
    except (OSError, ValueError, KeyError):
        pass
    root = os.path.expanduser(install_dir)
    env = dict(os.environ)
    env["DOTNET_ROOT"] = root
    env["PATH"] = os.pathsep.join([root, os.path.join(root, "tools"), os.path.expanduser("~/.local/bin"),
                                   env.get("PATH", "")])
    return env


# ------------------------------------------------------------
# git：基準 commit 與 /checkmate 快照
#   refs/exercism/<slug>/baseline      題目前置作業（下載、移除 Skip、翻譯）完成後的 commit。
#                                      之後 diff 基準 → 現在 = 使用者實際寫的內容（不會把 stub 原有的寫法誤認成使用者的）。
#   refs/exercism/<slug>/checkmate-N   第 N 次 /checkmate 當下的題目資料夾（commit 物件，用暫時的 index 建立）。
#                                      不動 working tree / index / branch，不出現在 git log，git push 預設也不會推。
#   列出：git for-each-ref refs/exercism/    刪除：git update-ref -d <ref>
# ------------------------------------------------------------
SNAPSHOT = re.compile(r"/checkmate-(\d+)$")


def git(*args, env=None):
    return subprocess.run(["git", *args], cwd=PROJECT_DIR, capture_output=True, text=True, env=env)


def rel(folder):
    return os.path.relpath(folder, PROJECT_DIR)


def ref_base(slug):
    return "refs/exercism/{}/".format(slug)


def resolve(ref):
    r = git("rev-parse", "--verify", "--quiet", ref + "^{commit}")
    return r.stdout.strip() if r.returncode == 0 else None


def commit_folder(folder, message):
    """只 add 並 commit 這個資料夾。回傳 (狀態, 說明)，狀態：committed / clean（沒有變更）/ error。"""
    p = rel(folder)
    a = git("add", "--", p)
    if a.returncode != 0:
        return "error", a.stderr.strip()
    if git("diff", "--cached", "--quiet", "--", p).returncode == 0:
        return "clean", ""
    c = git("commit", "-m", message, "--", p)
    return ("committed", "") if c.returncode == 0 else ("error", (c.stdout + c.stderr).strip())


def set_baseline(folder):
    """資料夾沒有未 commit 的變更時，把目前 HEAD 記成這題的基準。回傳是否成功。"""
    if git("status", "--porcelain", "--", rel(folder)).stdout.strip():
        return False
    head = resolve("HEAD")
    return bool(head) and git("update-ref", ref_base(os.path.basename(folder)) + "baseline", head).returncode == 0


def snapshots(slug):
    """[(N, sha)]，依 N 排序。"""
    r = git("for-each-ref", "--format=%(refname) %(objectname)", ref_base(slug))
    out = []
    for line in r.stdout.splitlines():
        name, _, sha = line.partition(" ")
        m = SNAPSHOT.search(name)
        if m:
            out.append((int(m.group(1)), sha))
    return sorted(out)


def take_snapshot(folder):
    """把目前的題目資料夾存成 refs/exercism/<slug>/checkmate-N。回傳 (N, sha)；失敗回傳 (None, 錯誤訊息)。"""
    slug, p = os.path.basename(folder), rel(folder)
    with tempfile.TemporaryDirectory() as td:
        env = dict(os.environ, GIT_INDEX_FILE=os.path.join(td, "index"))
        for args in (("read-tree", "HEAD"), ("add", "-A", "--", p)):
            r = git(*args, env=env)
            if r.returncode != 0:
                return None, r.stderr.strip()
        tree = git("write-tree", env=env)
        if tree.returncode != 0:
            return None, tree.stderr.strip()
    n = (snapshots(slug) or [(0, "")])[-1][0] + 1
    c = git("commit-tree", tree.stdout.strip(), "-p", "HEAD", "-m", "checkmate snapshot {} #{}".format(p, n))
    if c.returncode != 0:
        return None, c.stderr.strip()
    sha = c.stdout.strip()
    u = git("update-ref", ref_base(slug) + "checkmate-{}".format(n), sha)
    return (n, sha) if u.returncode == 0 else (None, u.stderr.strip())


def folder_diff(a, b, folder, max_lines=200):
    """a → b 在這個資料夾內的 diff（不含 conversation.md）。超過 max_lines 行就截斷。"""
    p = rel(folder)
    r = git("diff", a, b, "--", p, ":(exclude){}/conversation.md".format(p))
    if r.returncode != 0:
        return "（diff 失敗：{}）".format(r.stderr.strip())
    lines = r.stdout.splitlines()
    if not lines:
        return "（沒有變更）"
    if len(lines) > max_lines:
        lines = lines[:max_lines] + ["…（共 {} 行，只列前 {} 行；完整內容：git diff {} {} -- {}）".format(len(lines), max_lines, a[:12], b[:12], p)]
    return "\n".join(lines)
