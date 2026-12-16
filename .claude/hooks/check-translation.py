#!/usr/bin/env python3
# ============================================================
# 檔案：check-translation.py
# 功能：Stop hook（project 層級）。驗收「新下載題目」的 README.md 翻譯：
#       每段英文敘述都要有繁體中文翻譯，且中文標點排版合格（規則在 .claude/scripts/readme_rules.py）。
#       沒完成就回傳 block，要求 Claude 補完才能結束這一輪（同一題最多擋 MAX_BLOCKS 次，避免無限迴圈）。
#       完成後（或擋滿 MAX_BLOCKS 次放行時）清掉該 session 的待驗收狀態，並建立「基準」：
#       commit 這一題的資料夾（訊息 "Set up csharp/<slug>"，內容 = 下載 + 移除 Skip + 翻譯），
#       再把該 commit 記成 refs/exercism/<slug>/baseline。/checkmate 用它算出「使用者實際寫了什麼」。
#       結果用 systemMessage 顯示給使用者。commit 只在本機，不會 push。
# 待驗收狀態：~/.cache/solve-exercism-setup-state.json（以 session_id 為 key），
#             由 unskip-after-download.py 在成功下載新題目時寫入。只驗收新下載的題目，不管舊題目。
# 安全：任何例外一律 exit 0，hook 壞掉不能卡住 Claude。
# ============================================================
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from exercise_common import PROJECT_DIR, SETUP_STATE_FILE, commit_folder, rel, set_baseline  # noqa: E402
from readme_rules import punct_violations, untranslated  # noqa: E402

MAX_BLOCKS = 3


def make_baseline(folder):
    """前置作業完成：commit 這一題的資料夾（Set up csharp/<slug>），並把它記成基準 ref。回傳給使用者看的一行訊息。"""
    p = rel(folder)
    status, detail = commit_folder(folder, "Set up {}".format(p))
    if status == "error":
        return "[check-translation hook] {} 的基準 commit 失敗：{}（/checkmate 會沒有基準 diff）".format(p, detail)
    if not set_baseline(folder):
        return "[check-translation hook] {} 還有未 commit 的變更，沒有建立基準".format(p)
    return "[check-translation hook] 已建立基準：{}（{}）".format(p, "commit: Set up " + p if status == "committed" else "沒有新變更，用目前 HEAD")


def main():
    data = json.load(sys.stdin)
    session = data.get("session_id", "")
    try:
        with open(SETUP_STATE_FILE, encoding="utf-8") as f:
            state = json.load(f)
    except (OSError, json.JSONDecodeError):
        return
    pending = state.get(session)
    if not pending:
        return
    readme = os.path.join(pending["dir"], "README.md")
    issues = []
    if os.path.isfile(readme):
        with open(readme, encoding="utf-8") as f:
            text = f.read()
        issues = ["第 {} 行：{}".format(no, msg) for no, msg in untranslated(text)]
        issues += ["第 {} 行 '{}' 後面沒有空格（…{}…）".format(no, p, ctx) for no, p, ctx in punct_violations(text)]
    done = not issues
    if not done:
        pending["blocks"] = pending.get("blocks", 0) + 1
        if pending["blocks"] > MAX_BLOCKS:  # 擋太多次就放行，避免卡死；剩下的交給使用者決定
            done, issues = True, []
    if done:
        del state[session]
    with open(SETUP_STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f)
    if done:
        print(json.dumps({"systemMessage": make_baseline(pending["dir"])}, ensure_ascii=False))
    if issues:
        more = "" if len(issues) <= 8 else "（共 {} 處，只列前 8 處）".format(len(issues))
        reason = ("[check-translation hook] {} 的翻譯還沒完成：{}{}。請依 .claude/CLAUDE.md「Translate README.md」的規則補完後才能結束。").format(
            os.path.relpath(readme, PROJECT_DIR), "；".join(issues[:8]), more)
        print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # hook 壞掉不能卡住 Claude
        print("check-translation: {}".format(exc), file=sys.stderr)
    sys.exit(0)
