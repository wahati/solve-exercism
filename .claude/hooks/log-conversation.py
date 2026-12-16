#!/usr/bin/env python3
# ============================================================
# 檔案：log-conversation.py
# 功能：Claude Code 的 Stop hook（project 層級）。每一輪結束時，把「這一輪的 User 訊息 + Claude 回覆」
#       append 到 csharp/<slug>/conversation.md，取代要 Claude 自己寫檔的步驟。
#       （從 solve-data-lemur 移植；差別：快照的是 solution 的 .cs 檔，不是 answer.sql。）
#
# 開關：不比對訊息文字。記錄開或關、記到哪個資料夾，全部看狀態檔 ~/.cache/solve-exercism-log-state.json
#       （以 session_id 為 key），由 /checkmate 透過 .claude/scripts/logctl.py 開啟、/stalemate 透過 finish.py 關閉。
#       欄位說明見 .claude/scripts/exercise_common.py。
#
# 運作方式：
#   1. 從 stdin 取得 transcript_path，解析 JSONL，找出最後一則「真正的」使用者訊息
#      （type=user、非 isMeta、非 tool_result），以及它之後所有 assistant 的 text block。
#      斜線指令（/checkmate）在 transcript 裡是 <command-name> 標籤，這裡會還原成 "/checkmate 參數"。
#   2. 依固定格式 append：  [---\n][### User Solution (<檔名>)\n```csharp\n<內容>\n```\n\n]### User\n<訊息>\n\n### Claude\n<回覆>\n
#      "### User Solution" 只出現在 /checkmate 那一輪，內容是寫入當下的 solution 檔。
#      第一筆不寫開頭的 ---，否則會被 VSCode 當成 YAML frontmatter；筆與筆之間留空行再放 ---。
#
# 重複觸發：同一輪若 Stop 被觸發多次，會用「session + 使用者訊息 uuid」判斷，把上一次寫的那筆換成最新的，不會重複。
# 安全：任何例外一律 exit 0，hook 壞掉不能卡住 Claude。只會動 conversation.md，不碰 solution / 測試檔。
# 手動試跑：echo '{"transcript_path":"...","session_id":"..."}' | python3 log-conversation.py
# ============================================================
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from exercise_common import STATE_FILE, load_state, save_state, solution_files  # noqa: E402,F401

SYSTEM_REMINDER = re.compile(r"<system-reminder>.*?</system-reminder>", re.DOTALL)
COMMAND_NAME = re.compile(r"<command-name>\s*/?([^<\s]+)\s*</command-name>")
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.DOTALL)


def load_entries(path):
    entries = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return entries


def user_text(entry):
    """回傳真正的使用者訊息文字；不是使用者輸入（tool_result、meta、sidechain）回傳 None。"""
    if entry.get("type") != "user" or entry.get("isMeta") or entry.get("isSidechain"):
        return None
    content = (entry.get("message") or {}).get("content")
    if isinstance(content, str):
        text = content
    elif isinstance(content, list):
        if any(b.get("type") == "tool_result" for b in content if isinstance(b, dict)):
            return None
        text = "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    else:
        return None
    text = SYSTEM_REMINDER.sub("", text).strip()
    cmd = COMMAND_NAME.search(text)
    if cmd:  # 斜線指令：還原成使用者實際打的 "/name args"
        args = COMMAND_ARGS.search(text)
        text = "/" + cmd.group(1) + ((" " + args.group(1).strip()) if args and args.group(1).strip() else "")
    return text or None


def assistant_blocks(entry):
    if entry.get("type") != "assistant" or entry.get("isSidechain"):
        return []
    content = (entry.get("message") or {}).get("content")
    return content if isinstance(content, list) else []


def solution_block(folder):
    """/checkmate 那一輪：把當下的 solution 檔做成 '### User Solution (<檔名>)' 區塊（可能有多個檔）。
    內容若含 ``` 就把外層 fence 拉長，避免 Markdown 被截斷。檔案讀不到或是空的就略過。"""
    out = ""
    for path in solution_files(folder):
        try:
            with open(path, encoding="utf-8") as f:
                code = f.read().strip("\n").rstrip()
        except OSError:
            continue
        if not code.strip():
            continue
        fence = "```"
        while fence in code:
            fence += "`"
        out += "### User Solution ({})\n{}csharp\n{}\n{}\n\n".format(os.path.basename(path), fence, code, fence)
    return out


def main():
    data = json.load(sys.stdin)
    session = data.get("session_id", "")
    state = load_state()
    sess = state.get(session) or {}
    folder = sess.get("armed")
    if not folder or not os.path.isdir(folder):  # 關閉（或從沒開過）：什麼都不記
        return

    transcript = data.get("transcript_path")
    if not transcript or not os.path.isfile(transcript):
        return
    entries = load_entries(transcript)
    last_user = None
    for i, e in enumerate(entries):
        if user_text(e) is not None:
            last_user = i
    if last_user is None:
        return
    user_msg = user_text(entries[last_user])
    turn_uuid = entries[last_user].get("uuid") or str(last_user)

    texts = []
    for e in entries[last_user + 1:]:
        for b in assistant_blocks(e):
            if isinstance(b, dict) and b.get("type") == "text" and b.get("text", "").strip():
                texts.append(b["text"].strip())
    # transcript 可能還沒 flush 最後一段，以 stdin 的 last_assistant_message 補上
    last_msg = (data.get("last_assistant_message") or "").strip()
    if last_msg and (not texts or texts[-1] != last_msg):
        texts.append(last_msg)
    if not texts:
        return

    log_path = os.path.join(folder, "conversation.md")
    existing = b""
    if os.path.exists(log_path):
        with open(log_path, "rb") as f:
            existing = f.read()

    # 同一輪重複觸發：把上一次寫的那筆換掉
    same_turn = (sess.get("uuid") == turn_uuid and sess.get("path") == log_path
                 and sess.get("start", 0) <= len(existing))
    if same_turn:
        existing = existing[: sess["start"]]
    elif existing and not existing.endswith(b"\n\n"):
        # 上一筆與新的 "---" 之間要留空行，否則 Markdown 會把上一筆最後一行當成 setext heading
        existing += b"\n" if existing.endswith(b"\n") else b"\n\n"

    # /checkmate 那一輪（submit 旗標）才附上當下的 solution；同一輪重複觸發時沿用上次的決定
    answered = bool(sess.get("submit")) or (same_turn and bool(sess.get("answered")))
    solution = solution_block(folder) if answered else ""

    start = len(existing)
    sep = "---\n" if existing else ""
    entry_text = "{}{}### User\n{}\n\n### Claude\n{}\n".format(sep, solution, user_msg, "\n\n".join(texts))
    with open(log_path, "wb") as f:
        f.write(existing + entry_text.encode("utf-8"))

    state[session] = {"uuid": turn_uuid, "path": log_path, "start": start, "armed": folder,
                      "submit": False, "answered": answered}
    save_state(state)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # hook 壞掉不能卡住 Claude
        print("log-conversation: {}".format(exc), file=sys.stderr)
    sys.exit(0)
