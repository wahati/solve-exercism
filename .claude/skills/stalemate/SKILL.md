---
name: stalemate
description: 結束這一題：本機 dotnet test 全過後 exercism submit，並 commit 這一題的資料夾，然後關閉 conversation.md 記錄。只由使用者手動輸入 /stalemate 觸發。
disable-model-invocation: true
allowed-tools: Bash(python3 "$(git rev-parse --show-toplevel)"/.claude/scripts/finish.py:*)
argument-hint: "[題目 slug，省略則用目前正在記錄的題目]"
---

收尾動作（照下面這一行原樣執行並使用它的輸出；只在使用者輸入 /stalemate 時執行，其他時候不要自己跑）：

!`python3 "$(git rev-parse --show-toplevel)"/.claude/scripts/finish.py ${CLAUDE_SESSION_ID} "$ARGUMENTS"`

上面每一行 `[finish]` 是一個步驟的結果。請用繁體中文簡短回報（最多幾句話），不要再做其他事：

1. 全部成功（有 4/4 那一行）：說明已 submit 與 commit，附上 submit 回傳的 URL，並提醒使用者到 Exercism 網站確認伺服器端的測試結果，通過的話在網站上按「Mark as complete」（CLI 做不到，submit 後只會是 solved）。結果不對的話，修正後再 /checkmate，最後再 /stalemate 重新 submit。接著告訴使用者可以說出下一題的名稱。
2. 中途失敗（本機測試沒過、submit 失敗、錯誤）：照實轉述是哪一步、為什麼停下來，並說明沒有做後面的步驟、記錄仍然開啟。測試沒過時可以指出是哪個測試失敗，但不要在這一輪給解答，也不要檢查 solution。
3. 不要自己重跑 `exercism submit`、`git commit` 或 `dotnet test`，不要修改任何檔案。
