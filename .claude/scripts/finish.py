#!/usr/bin/env python3
# ============================================================
# 檔案：finish.py
# 功能：/stalemate 的收尾動作。由 /stalemate skill 以 inline shell（!`...`）呼叫，skill 載入時由 harness 直接執行。
#       只有使用者手動輸入 /stalemate 才會跑到這裡（skill 設定 disable-model-invocation），所以 submit 與 commit
#       都是使用者明確要求的動作，Claude 不會自己觸發。
#
# 步驟（任何一步失敗就停在那一步，後面的都不做，記錄維持開啟，讓使用者繼續修正）：
#   1. 決定題目：命令列參數 > 這個 session 目前記錄的題目（/checkmate 設定的）> solution 最近被修改的題目
#   2. dotnet test 全過（本機驗證）。沒全過就不 submit
#   3. exercism submit <solution 檔>（上傳到 Exercism；之後可重複 submit 覆蓋，所以結果不對可以修正後再來一次）
#   4. git commit：只 add 並 commit csharp/<slug>/（含 conversation.md），不碰其他檔案
#   5. 關閉記錄（狀態檔 armed = None）。/stalemate 這一輪本身不會寫進 conversation.md
#      → 所以 commit 時 conversation.md 已經是完整的（最後一筆是 stalemate 之前那一輪）
#
# 用法：finish.py <session_id> [<slug>]
# 輸出：每一步一行 [finish] ...（會嵌進 skill 的 prompt，Claude 看得到並轉述給使用者）。
# 注意：exercism submit 只會印出 solution 頁面 URL；伺服器端的測試結果要到網站上看（CLI 不回報）。
# ============================================================
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from exercise_common import PROJECT_DIR, load_state, pick_exercise, save_state, solution_files, tool_env  # noqa: E402


def run(cmd, cwd, timeout):
    return subprocess.run(cmd, cwd=cwd, env=tool_env(), capture_output=True, text=True, timeout=timeout,
                          stdin=subprocess.DEVNULL)


def tail(text, n=15):
    lines = [l for l in text.strip().splitlines() if l.strip()]
    return "\n".join(lines[-n:])


def main(argv):
    if len(argv) < 2:
        print("[finish] 用法：finish.py <session_id> [<slug>]")
        return
    session = argv[1].strip()
    if not session or "${" in session:
        print("[finish] 錯誤：沒有拿到 session id（${CLAUDE_SESSION_ID} 沒被替換），什麼都沒做")
        return
    state = load_state()
    arg = " ".join(argv[2:]).strip()
    armed = (state.get(session) or {}).get("armed")
    if arg:
        folder, err = pick_exercise(arg)
    elif armed and os.path.isdir(armed):
        folder, err = armed, None
    else:
        folder, err = pick_exercise("")
    if err:
        print("[finish] 錯誤：{}。什麼都沒做".format(err))
        return
    rel = os.path.relpath(folder, PROJECT_DIR)
    slug = os.path.basename(folder)
    files = solution_files(folder)
    if not files:
        print("[finish] 錯誤：{} 找不到 solution 檔（看 .exercism/config.json 的 files.solution）。什麼都沒做".format(rel))
        return

    # 2. 本機測試
    t = run(["dotnet", "test"], folder, 300)
    if t.returncode != 0:
        print("[finish] 本機 dotnet test 沒有全過（{}）。未 submit、未 commit，記錄維持開啟。最後輸出：\n{}".format(rel, tail(t.stdout + t.stderr)))
        return
    print("[finish] 1/4 本機 dotnet test 全過：{}".format(rel))

    # 3. submit
    s = run(["exercism", "submit"] + [os.path.relpath(p, folder) for p in files], folder, 60)
    if s.returncode != 0:
        print("[finish] exercism submit 失敗：{}。未 commit，記錄維持開啟".format(tail(s.stdout + s.stderr)))
        return
    print("[finish] 2/4 exercism submit 完成：{}".format(" ".join((s.stdout + s.stderr).split()) or "(沒有輸出)"))

    # 4. commit（只動這一題的資料夾）
    pathspec = os.path.relpath(folder, PROJECT_DIR)
    g = subprocess.run(["git", "add", "--", pathspec], cwd=PROJECT_DIR, capture_output=True, text=True)
    if g.returncode != 0:
        print("[finish] git add 失敗：{}。（submit 已完成，只有 commit 沒做）".format(tail(g.stderr)))
    else:
        staged = subprocess.run(["git", "diff", "--cached", "--quiet", "--", pathspec], cwd=PROJECT_DIR)
        if staged.returncode == 0:
            print("[finish] 3/4 {} 沒有新的變更，不需要 commit".format(pathspec))
        else:
            c = subprocess.run(["git", "commit", "-m", "Solve {}".format(pathspec), "--", pathspec],
                               cwd=PROJECT_DIR, capture_output=True, text=True)
            if c.returncode != 0:
                print("[finish] git commit 失敗：{}。（submit 已完成，只有 commit 沒做）".format(tail(c.stdout + c.stderr)))
            else:
                print("[finish] 3/4 已 commit：Solve {}".format(pathspec))

    # 5. 關閉記錄
    entry = state.get(session) or {}
    entry.update({"armed": None, "submit": False})
    state[session] = entry
    save_state(state)
    print("[finish] 4/4 記錄已關閉。請到上面的網址確認伺服器端的測試結果：通過的話在網站上按「Mark as complete」"
          "（CLI 沒有標記完成的指令，submit 後只會是 solved）；不對的話修正後再 /checkmate，最後再 /stalemate 重新 submit")


if __name__ == "__main__":
    try:
        main(sys.argv)
    except Exception as exc:  # 不能讓 skill 載入失敗
        print("[finish] 錯誤：{}".format(exc))
    sys.exit(0)
