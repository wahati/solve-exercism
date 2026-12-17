# C# 練習路線圖

目標：提升工程師水準（不是只解題）。依序：**Phase A**（面試常見觀念，全部做完）→ **Phase B**（實作 / 設計 / 優化，不一定做完，可被 Application 練習取代）。

- 狀態：`[ ]` 未開始、`[~]` 進行中、`[x]` 完成（`/stalemate` 並在網站 Mark as complete）、`[-]` 略過
- difficulty 取自 upstream [config.json](https://raw.githubusercontent.com/exercism/csharp/main/config.json)（1–3 Easy、4–7 Medium、8–10 Hard）
- 已移除（入門題，沒有 review 價值）：`hello-world`、`bird-watcher`、`lucians-luscious-lasagna`。repo 只保留 ROADMAP 內的題目

## Phase A：面試常見觀念（草案，待使用者提供的參考資料定稿）

### A1. 型別系統與記憶體
- [ ] `land-grab-in-space`：struct、value type vs reference type
- [ ] `secure-munchester-united`：casting、`is` / `as`、pattern
- [ ] `hyper-optimized-telemetry`：integral numbers、byte 表示
- [ ] `hyperinflation-hits-hyperia`：overflow、`checked` / `unchecked`

### A2. OOP 與型別設計
- [ ] `wizards-and-warriors`：inheritance、`virtual` / `override` / `abstract`
- [ ] `remote-control-competition`：interface、`IComparable<T>`、ordering
- [ ] `remote-control-cleanup`：nested types、access modifiers
- [ ] `wizards-and-warriors-2`：method overloading、named / optional parameters
- [ ] `hyperia-forex`：operator overloading
- [ ] `weighing-machine`：properties
- [ ] `developer-privileges`：object initializers

### A3. 相等性與不可變性
- [ ] `faceid-2`：`Equals` / `GetHashCode`、`HashSet<T>`
- [ ] `authentication-system`：`const` / `readonly`、defensive copying、readonly collections

### A4. Null、例外、資源
- [ ] `tim-from-marketing`：nullability（nullable reference types）
- [ ] `calculator-conundrum`：exceptions
- [ ] `instruments-of-texas`：custom exceptions、exception filters（`when`）
- [ ] `object-relational-mapping`：`IDisposable`、resource cleanup
- [ ] `orm-in-one-go`：`using`、resource lifetime

### A5. Collection、Generic、Extension
- [ ] `tracks-on-tracks-on-tracks`：generic types、`List<T>`
- [ ] `international-calling-connoisseur`：`Dictionary<TKey, TValue>`
- [ ] `log-analysis`：extension methods

### A6. 字串與時間
- [ ] `squeaky-clean`：`char`、`StringBuilder`
- [ ] `beauty-salon-goes-global`：`DateTime` vs `DateTimeOffset`、`TimeZoneInfo`
- [ ] `parsing-log-files`：regular expressions

### A7. 補缺口（Exercism 沒有 concept 題，用 practice 題補）
- [ ] `accumulate`（2）、`strain`（3）：lambda、generic method、`IEnumerable<T>` / `yield`（LINQ 的底層原理、deferred execution）
- [ ] `bank-account`（4）：thread safety、`lock`
- [ ] `parallel-letter-frequency`（5）：`Task` / `Parallel`、concurrent collections
- [ ] `react`（9）：event、delegate

### A8. Exercism 沒有的主題（參考資料 + Application + 問答）
- `async` / `await`、`Task`、`ConfigureAwait`、deadlock
- LINQ 細節（`IEnumerable` vs `IQueryable`、multiple enumeration）
- record、pattern matching（property / list patterns）
- GC、`Span<T>` / `Memory<T>`、boxing
- DI 與 service lifetime（Singleton / Scoped / Transient）、ASP.NET Core middleware pipeline、EF Core

## Phase B：實作 / 設計 / 優化（循序漸進，可被 Application 取代）

### B1. 演算法與資料結構暖身（3）
- [ ] `isogram`：`HashSet` vs `bool[26]` vs bitmask
- [ ] `scrabble-score`：`Dictionary` vs `switch` vs array lookup
- [ ] `sieve`：O(n log log n)、`bool[]` vs `BitArray`
- [ ] `binary-search`：off-by-one、overflow、`Span<T>`
- [ ] `secret-handshake`：bit manipulation

### B2. 建模與 API 設計（3–5）
- [ ] `robot-simulator`（3）、`grade-school`（3）
- [ ] `circular-buffer`（4）、`word-count`（4）
- [ ] `binary-search-tree`（5）、`linked-list`（5）：generic data structures

### B3. 重構（5，最接近日常工作）
- [ ] `tree-building`、`markdown`、`ledger`

### B4. 進階設計（6+，選做）
- [ ] `rest-api`（6）
- [ ] `zipper`（10）、`forth`（10）
