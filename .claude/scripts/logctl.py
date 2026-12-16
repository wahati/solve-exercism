#!/usr/bin/env python3
# ============================================================
# 檔案：logctl.py
# 功能：conversation.md 記錄的「開關」。由 /checkmate skill 以 inline shell（!`...`）呼叫，
#       skill 載入時由 harness 直接執行，不靠 Claude 決定要不要跑。
#       只負責改狀態檔；真正寫 conversation.md 的是 Stop hook（log-conversation.py），它每次都讀這份狀態檔。
#       （/stalemate 的關閉記錄由 finish.py 在 submit 成功後做，不經過這裡；off 只留給手動使用。）
#
# 用法：
#   logctl.py on  <session_id> [<slug> | csharp/<slug>]   開啟記錄，標記「這一輪是提交（要附 solution 快照）」
#   logctl.py off <session_id>                            關閉記錄
#   - on 沒給題目：自動選「solution 檔最近被修改過」的題目。
#   - on 順便跑一次 unskip.py：使用者自己用 `! exercism download` 下載時 hook 不會觸發，這裡補上（冪等）。
# 狀態檔與欄位說明見 exercise_common.py。
# 輸出：一行狀態訊息（會被 skill 載入時嵌進 prompt，Claude 看得到）。
# ============================================================
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exercise_common import PROJECT_DIR, load_state, pick_exercise, save_state  # noqa: E402
from unskip import unskip_dir  # noqa: E402


def main(argv):
    if len(argv) < 3 or argv[1] not in ("on", "off"):
        print("[logctl] 用法：logctl.py on|off <session_id> [<slug>]")
        return
    action, session = argv[1], argv[2].strip()
    if not session or "${" in session:
        print("[logctl] 錯誤：沒有拿到 session id（${CLAUDE_SESSION_ID} 沒被替換），記錄狀態沒有更動")
        return
    state = load_state()
    entry = state.get(session) or {}
    if action == "off":
        entry.update({"armed": None, "submit": False})
        state[session] = entry
        save_state(state)
        print("[logctl] 記錄已關閉：之後的輪次不會寫入 conversation.md，直到下次 /checkmate")
        return
    folder, err = pick_exercise(" ".join(argv[3:]))
    if err:
        print("[logctl] 錯誤：{}。記錄狀態沒有更動".format(err))
        return
    removed = unskip_dir(folder)
    entry.update({"armed": folder, "submit": True})
    state[session] = entry
    save_state(state)
    note = "（補移除了 {} 個 Skip）".format(removed) if removed else ""
    print("[logctl] 記錄已開啟：{}（這一輪會附上 solution 快照）{}".format(os.path.relpath(folder, PROJECT_DIR), note))


if __name__ == "__main__":
    try:
        main(sys.argv)
    except Exception as exc:  # 不能讓 skill 載入失敗
        print("[logctl] 錯誤：{}".format(exc))
    sys.exit(0)
