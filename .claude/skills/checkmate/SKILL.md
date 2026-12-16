---
name: checkmate
description: 提交目前的 solution：開啟（或持續）conversation.md 記錄，並請 Claude 在本機驗證（dotnet test）、給 hint、討論優化。不會 submit 到 Exercism。只由使用者手動輸入 /checkmate 觸發。
disable-model-invocation: true
allowed-tools: Bash(python3 "$(git rev-parse --show-toplevel)"/.claude/scripts/logctl.py:*)
argument-hint: "[題目 slug，省略則自動選最近修改 solution 的題目]"
---

記錄開關（載入這個 skill 時已由 harness 執行，不是你要做的事）：

!`python3 "$(git rev-parse --show-toplevel)"/.claude/scripts/logctl.py on ${CLAUDE_SESSION_ID} "$ARGUMENTS"`

使用者提交了目前的 solution，請照 .claude/CLAUDE.md 的 Mandatory Workflow 處理：

1. 上面那行訊息裡的資料夾就是這次要檢查的題目。如果訊息顯示「錯誤」，只要告訴使用者錯誤內容，不要檢查 solution。
2. 先用 Read 讀該題的 `README.md`（題目說明）與 solution 檔（`.exercism/config.json` 的 `files.solution`），需要時再讀測試檔。
3. 在該題資料夾執行 `dotnet test`（測試已全部啟用）。測試沒過：只給 hint，指出是哪個測試、哪個概念，不給完整答案。
4. 測試全過之後：依 .claude/CLAUDE.md 的「Optimization Review」，主動提出 2–4 個針對這份 solution 與題目要求的優化問題（複雜度、allocation、資料結構 / API 選擇、edge case、idiomatic C# 與可讀性取捨），指出是哪一行或哪個寫法。先讓使用者回答，再確認或修正他的推理，之後才比較替代寫法。測試沒過時先給 hint，除非整個做法的複雜度方向就錯了。
5. 沒有更多值得優化的地方時直接說明，不要硬擠問題，並提醒使用者可以輸入 /stalemate 收尾（本機測試 → exercism submit → commit）。
6. 不要自己寫或改 `conversation.md`（由 Stop hook 記錄），不要修改 solution 與測試檔，也不要執行 `exercism submit` 或任何 git commit（那是 /stalemate 的工作）。
