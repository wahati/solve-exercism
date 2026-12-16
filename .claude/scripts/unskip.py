#!/usr/bin/env python3
# ============================================================
# 檔案：unskip.py
# 功能：把 Exercism C# 題目測試檔裡的 Skip 屬性全部移除，讓所有測試一開始就啟用。
#       例如 [Fact(Skip = "Remove this Skip property to run this test")] → [Fact]
# 哪些檔案：題目資料夾 .exercism/config.json 的 files.test 列的檔案；讀不到時退回 *Tests.cs。
#           只動測試檔，不碰 solution。
# 冪等：重複執行沒有副作用（沒有 Skip 就什麼都不改）。
# 用法：unskip.py <題目資料夾>...        輸出每個資料夾移除了幾個 Skip
# 呼叫者：.claude/hooks/unskip-after-download.py（exercism download 之後自動）；
#         使用者自己用 `! exercism download` 下載時 hook 不會觸發，/checkmate 也會再跑一次當保險。
# 注意：Exercism 伺服器驗證用的是它自己的測試檔，上傳的只有 solution，所以本機改測試檔不影響 submit。
# ============================================================
import glob
import json
import os
import re
import sys

STRING = r'"(?:[^"\\]|\\.)*"'
ONLY_ARG = re.compile(r"\(\s*Skip\s*=\s*" + STRING + r"\s*\)")       # [Fact(Skip = "...")] → [Fact]
FIRST_ARG = re.compile(r"Skip\s*=\s*" + STRING + r"\s*,\s*")        # [Fact(Skip = "...", X = 1)]
LATER_ARG = re.compile(r"\s*,\s*Skip\s*=\s*" + STRING)              # [Fact(X = 1, Skip = "...")]


def test_files(exercise_dir):
    try:
        with open(os.path.join(exercise_dir, ".exercism", "config.json"), encoding="utf-8") as f:
            names = json.load(f)["files"]["test"]
        files = [os.path.join(exercise_dir, n) for n in names]
    except (OSError, ValueError, KeyError):
        files = glob.glob(os.path.join(exercise_dir, "*Tests.cs"))
    return [p for p in files if os.path.isfile(p)]


def unskip_text(text):
    total = 0
    for rx, repl in ((ONLY_ARG, ""), (FIRST_ARG, ""), (LATER_ARG, "")):
        text, n = rx.subn(repl, text)
        total += n
    return text, total


def unskip_dir(exercise_dir):
    removed = 0
    for path in test_files(exercise_dir):
        with open(path, encoding="utf-8", newline="") as f:  # newline="" 保留原本的換行字元
            text = f.read()
        new, n = unskip_text(text)
        if n:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
            removed += n
    return removed


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    for d in sys.argv[1:]:
        print("{}: removed {} Skip".format(d, unskip_dir(d)))


if __name__ == "__main__":
    main()
