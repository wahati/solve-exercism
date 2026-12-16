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
#   - on 也會把當下的題目資料夾存成快照 refs/exercism/<slug>/checkmate-N，並印出兩份 diff（不含 conversation.md）：
#       基準 → 這次：使用者實際寫的內容（基準由 check-translation.py 在前置作業完成時建立）
#       上次 checkmate → 這次：兩次提交之間改了什麼
#     細節見 exercise_common.py 的 git 區段。
# 狀態檔與欄位說明見 exercise_common.py。
# 輸出：一行狀態訊息（會被 skill 載入時嵌進 prompt，Claude 看得到）。
# ============================================================
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exercise_common import (PROJECT_DIR, folder_diff, load_state, pick_exercise, ref_base, resolve,  # noqa: E402
                             save_state, snapshots, take_snapshot)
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
    report_diffs(folder)


def report_diffs(folder):
    """存這次 /checkmate 的快照，並印出「基準 → 這次」（使用者實際寫的內容）與「上次 → 這次」的 diff。"""
    slug = os.path.basename(folder)
    prev = snapshots(slug)
    n, sha = take_snapshot(folder)
    if n is None:
        print("[logctl] 快照失敗（{}），這次沒有 diff 可看".format(sha))
        return
    print("[logctl] 已存快照 {}checkmate-{}".format(ref_base(slug), n))
    base = resolve(ref_base(slug) + "baseline")
    if base:
        print("[logctl] 基準 → 這次（= 使用者實際寫的內容；diff 以外的程式碼是 stub 原有的，不是使用者寫的）：\n" + folder_diff(base, sha, folder))
    else:
        print("[logctl] 這題沒有基準（{}baseline 不存在，例如在基準機制之前下載的題目）：無法從 git 分辨哪些是 stub 原有的內容，"
              "要判斷使用者寫了什麼，請對照 upstream 的 stub（https://github.com/exercism/csharp/tree/main/exercises）".format(ref_base(slug)))
    if prev:
        print("[logctl] 上次 checkmate-{} → 這次：\n".format(prev[-1][0]) + folder_diff(prev[-1][1], sha, folder))


if __name__ == "__main__":
    try:
        main(sys.argv)
    except Exception as exc:  # 不能讓 skill 載入失敗
        print("[logctl] 錯誤：{}".format(exc))
    sys.exit(0)
