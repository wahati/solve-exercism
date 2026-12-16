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

PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TRACK = "csharp"
STATE_FILE = os.path.expanduser("~/.cache/solve-exercism-log-state.json")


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
