#!/usr/bin/env python3
# ============================================================
# 檔案：unskip-after-download.py
# 功能：PostToolUse hook（project 層級，matcher: Bash）。Claude 成功執行 `exercism download` 之後：
#   1. 呼叫 .claude/scripts/unskip.py 把該題測試檔的 Skip 全部移除（使用者要求：所有測試一開始就啟用）。
#   2. 新題目判斷：成功下載 = 一定是新題目。如果這個 session 還在記錄「另一題」的 conversation.md
#      （上一題沒 /stalemate 就換題，或 /stalemate 中途失敗後放棄），就關閉記錄，避免新題目的對話寫進舊題目。
#   3. README 翻譯：把這題登記到 ~/.cache/solve-exercism-setup-state.json（待驗收），並提醒 Claude 翻譯 README.md；
#      Stop hook check-translation.py 驗收到翻完為止。
#
# 為什麼看「輸出」而不是解析指令：hook 的 matcher 只能比對 tool 名稱（Bash），不能比對指令內容，
#   所以每個 Bash 呼叫都會進來。解析指令字串會誤判（指令裡只是「提到」exercism download 也會觸發），
#   也找不到 --uuid 下載的題目。exercism CLI 成功時會印出 "Downloaded to\n<絕對路徑>"，直接取那個路徑最準：
#   只有真的下載成功才處理，不管用什麼參數下載。下載失敗（例如資料夾已存在）不會有這行，hook 就什麼都不做。
# 成功下載才輸出 additionalContext（翻譯提醒，加上有移除 Skip / 關閉記錄時的說明）；其他 Bash 呼叫安靜結束。
# 不會處理的情況：使用者自己用 `! exercism download`（hook 不觸發）；那種情況 /checkmate 會再跑一次 unskip.py。
# 安全：任何例外一律 exit 0，hook 壞掉不能卡住 Claude。
# 手動試跑：
#   echo '{"session_id":"s","tool_input":{"command":"exercism download --exercise=leap --track=csharp"},
#          "tool_response":{"stdout":"Downloaded to\n/abs/csharp/leap\n"}}' | python3 unskip-after-download.py
# ============================================================
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from exercise_common import PROJECT_DIR, SETUP_STATE_FILE, TRACK, is_exercise, load_state, save_state  # noqa: E402
from unskip import unskip_dir  # noqa: E402

DOWNLOADED = re.compile(r"Downloaded to\s*\n?\s*(/[^\s\"']+)")


def strings(obj):
    """tool_response 的格式不保證，把裡面所有字串都收集起來再找。"""
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v)


def main():
    data = json.load(sys.stdin)
    command = (data.get("tool_input") or {}).get("command") or ""
    if "exercism" not in command or "download" not in command:  # 便宜的快速排除，絕大多數 Bash 呼叫在這裡就結束
        return
    m = DOWNLOADED.search("\n".join(strings(data.get("tool_response"))))
    if not m:
        return
    folder = os.path.realpath(m.group(1))
    track_root = os.path.realpath(os.path.join(PROJECT_DIR, TRACK))
    if os.path.dirname(folder) != track_root or not is_exercise(folder):
        return
    rel = os.path.relpath(folder, PROJECT_DIR)
    notes = []

    removed = unskip_dir(folder)
    if removed:
        notes.append("已移除 {} 的 {} 個 Skip 屬性（使用者要求的固定流程，所有測試一開始就啟用；不用改回來，一開始很多測試失敗是預期的）".format(rel, removed))

    session = data.get("session_id", "")
    state = load_state()
    entry = state.get(session) or {}
    armed = entry.get("armed")
    if armed and os.path.realpath(armed) != folder:
        entry.update({"armed": None, "submit": False})
        state[session] = entry
        save_state(state)
        notes.append("這個 session 原本還在記錄 {} 的 conversation.md（那一題沒有 /stalemate 收尾）。已關閉記錄，新題目的對話不會寫進舊題目。"
                     "請告訴使用者：舊題目沒有 submit 也沒有 commit；之後要回去做可以 /checkmate {}".format(
                         os.path.relpath(armed, PROJECT_DIR), os.path.basename(armed)))

    # 3. README 翻譯：登記待驗收（Stop hook check-translation.py 會擋到翻完為止），並提醒 Claude
    if os.path.isfile(os.path.join(folder, "README.md")):
        try:
            with open(SETUP_STATE_FILE, encoding="utf-8") as f:
                setup = json.load(f)
        except (OSError, ValueError):
            setup = {}
        setup[session] = {"dir": folder, "blocks": 0}
        os.makedirs(os.path.dirname(SETUP_STATE_FILE), exist_ok=True)
        with open(SETUP_STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(setup, f)
        notes.append("請在這一輪依 .claude/CLAUDE.md「Translate README.md」的規則，在 {0}/README.md 每一段英文敘述下方補上繁體中文翻譯，"
                     "再簡述題目。Stop hook 會驗收翻譯，沒翻完會擋下。".format(rel))

    if notes:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                                 "additionalContext": "[download hook] " + "\n".join(notes)}},
                         ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # hook 壞掉不能卡住 Claude
        print("unskip-after-download: {}".format(exc), file=sys.stderr)
    sys.exit(0)
