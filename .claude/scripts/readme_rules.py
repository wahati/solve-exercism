# ============================================================
# 檔案：readme_rules.py
# 功能：共用模組（不是 hook）。題目 README.md 沉浸式翻譯的驗收規則，給兩個 hook 共用，避免規則各改各的：
#       - check-readme-format.py（PostToolUse）  Claude 寫入 README.md 後檢查標點排版（punct_violations）
#       - check-translation.py（Stop）           新下載的題目，檢查每段英文是否都有中文翻譯（untranslated）+ 標點排版
#
# 翻譯格式（與 solve-data-lemur 相同）：每一段英文敘述的「下一段」是它的繁體中文翻譯（中間空一行）；
#   清單項目則在該項目底下加一個巢狀子項目放翻譯。不翻譯標題、程式碼區塊、表格、連結定義。
# 不檢查的部分：
#   - "## Source" 之後（作者 / 貢獻者名單，每題都有，不翻譯）
#   - 開頭的固定歡迎段落（"Welcome to ..." / "If you need help running the tests ..."，每題都一樣）
#   - 去掉行內 `code`、網址之後，英文單字少於 2 個的行（例如只有 `Hello` 的清單項目）
# 標點規則：含中文的行，半形 , : ; 後面要接一個空格（例如「bottlenecks, 需要」）。
#   略過：表格列、程式碼區塊、行內 code、網址、markdown 連結網址、時間（00:00）、千分位（7,000）、行尾標點。
# ============================================================
import re

CJK = re.compile(r"[㐀-鿿豈-﫿]")
WORD = re.compile(r"[A-Za-z]{2,}")
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+")
LINK_DEF = re.compile(r"^\s*\[[^\]]+\]:\s*\S+")
INLINE_CODE = re.compile(r"`[^`]*`")
URL = re.compile(r"https?://\S+")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
PUNCT = re.compile(r"[,:;](?=\S)")
TIME_LIKE = re.compile(r"(?<=\d):(?=\d)")
THOUSANDS = re.compile(r"(?<=\d),(?=\d{3}\b)")
SOURCE_HEADING = re.compile(r"^##\s+Source\s*$")
SKIP_PREFIX = ("Welcome to ", "If you need help running the tests")


def scrub(line):
    line = LINK_TARGET.sub("]()", line)
    line = INLINE_CODE.sub("``", line)
    return URL.sub("", line)


def is_english(line):
    """要翻譯的英文行：沒有中文，且去掉 code / 網址後至少 2 個英文單字。"""
    return not CJK.search(line) and len(WORD.findall(scrub(line))) >= 2


def blocks(text):
    """切成區塊：(起始行號, [行], 種類)。種類：code（``` 區塊）、heading、text。遇到 '## Source' 就停。"""
    out, cur, start, fence = [], [], 0, None
    for no, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if fence is not None:
            fence[1].append(line)
            if s.startswith("```"):
                out.append((fence[0], fence[1], "code"))
                fence = None
            continue
        if s.startswith("```"):
            if cur:
                out.append((start, cur, "text"))
                cur = []
            fence = (no, [line])
            continue
        if SOURCE_HEADING.match(s):
            break
        if not s:
            if cur:
                out.append((start, cur, "text"))
                cur = []
            continue
        if s.startswith("#"):
            if cur:
                out.append((start, cur, "text"))
                cur = []
            out.append((no, [line], "heading"))
            continue
        if not cur:
            start = no
        cur.append(line)
    if cur:
        out.append((start, cur, "text"))
    return out


def skippable(lines):
    first = lines[0].strip()
    return (first.startswith(SKIP_PREFIX) or first.startswith("<!--") or first.startswith("|")
            or all(LINK_DEF.match(l) for l in lines))


def untranslated(text):
    """回傳 [(行號, 說明)]：還沒有中文翻譯的英文段落 / 清單項目。"""
    bl = blocks(text)
    issues = []
    for i, (start, lines, kind) in enumerate(bl):
        if kind != "text" or skippable(lines):
            continue
        items = [(j, len(m.group(1))) for j, l in enumerate(lines) for m in [LIST_ITEM.match(l)] if m]
        if items and items[0][0] == 0:  # 清單：每個英文項目底下要有含中文的子項目
            for k, (j, indent) in enumerate(items):
                if not is_english(lines[j]):
                    continue
                end = next((j2 for j2, ind2 in items[k + 1:] if ind2 <= indent), len(lines))
                if not any(CJK.search(l) for l in lines[j + 1:end]):
                    issues.append((start + j, "清單項目缺少中文子項目：" + lines[j].strip()[:40]))
            continue
        if not any(is_english(l) for l in lines):
            continue
        if any(CJK.search(l) for l in lines):
            issues.append((start, "中英文在同一段，翻譯要另起一段（中間空一行）：" + lines[0].strip()[:40]))
            continue
        nxt = bl[i + 1] if i + 1 < len(bl) else None
        if not (nxt and nxt[2] == "text" and any(CJK.search(l) for l in nxt[1])):
            issues.append((start, "英文段落下方缺少中文翻譯：" + lines[0].strip()[:40]))
    return issues


def punct_violations(text):
    """回傳 [(行號, 標點, 上下文)]：含中文的行裡，半形 , : ; 後面沒有空格的地方。"""
    found, in_fence = [], False
    for no, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or line.lstrip().startswith("|") or not CJK.search(line):
            continue
        s = TIME_LIKE.sub("", THOUSANDS.sub("", scrub(line)))
        for m in PUNCT.finditer(s):
            found.append((no, m.group(), s[max(0, m.start() - 8): m.end() + 8]))
    return found
