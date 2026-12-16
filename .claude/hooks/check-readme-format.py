#!/usr/bin/env python3
# ============================================================
# 檔案：check-readme-format.py
# 功能：PostToolUse hook（matcher: Write|Edit|MultiEdit）。Claude 寫入 csharp/<slug>/README.md 之後，
#       檢查中文翻譯的標點排版（半形 , : ; 後面要有空格），不合格就回傳 block 要求修正。
#       規則在 .claude/scripts/readme_rules.py（與 Stop hook check-translation.py 共用）。
#       這裡不檢查「有沒有翻完」：翻譯可能分好幾次 Edit 寫完，翻完沒有由 Stop hook 在這一輪結束時驗收。
# 安全：任何例外一律 exit 0，hook 壞掉不能卡住 Claude。
# 手動試跑：echo '{"tool_input":{"file_path":"/abs/csharp/x/README.md"}}' | python3 check-readme-format.py
# ============================================================
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from exercise_common import PROJECT_DIR, TRACK  # noqa: E402
from readme_rules import punct_violations  # noqa: E402


def is_readme(path):
    rel = os.path.relpath(os.path.realpath(path), os.path.realpath(PROJECT_DIR)).split(os.sep)
    return len(rel) == 3 and rel[0] == TRACK and rel[2] == "README.md"


def main():
    data = json.load(sys.stdin)
    path = (data.get("tool_input") or {}).get("file_path")
    if not path or not os.path.isfile(path) or not is_readme(path):
        return
    with open(path, encoding="utf-8") as f:
        found = punct_violations(f.read())
    if not found:
        return
    shown = "；".join("第 {} 行 '{}'（…{}…）".format(no, p, ctx) for no, p, ctx in found[:10])
    more = "" if len(found) <= 10 else "（共 {} 處，只列前 10 處）".format(len(found))
    reason = ("[check-readme-format hook] {}：中文翻譯排版不合格，半形 , : ; 後面要加一個空格（例如「bottlenecks, 需要」）。"
              "違規處：{}{}。請用 Edit 修正後再繼續。").format(os.path.relpath(path, PROJECT_DIR), shown, more)
    print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # hook 壞掉不能卡住 Claude
        print("check-readme-format: {}".format(exc), file=sys.stderr)
    sys.exit(0)
