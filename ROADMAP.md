# C# 練習路線圖

目標：提升工程師水準（不是只解題）。依序：**Phase A**（面試常見觀念，全部做完）→ **Phase B**（實作 / 設計 / 優化，不一定做完，可被 Application 練習取代）。

- 狀態：`[ ]` 未開始、`[~]` 進行中、`[x]` 完成（`/stalemate` 並在網站 Mark as complete）、`[-]` 略過
- difficulty 取自 upstream [config.json](https://raw.githubusercontent.com/exercism/csharp/main/config.json)（1–3 Easy、4–7 Medium、8–10 Hard）
- 已移除（入門題，沒有 review 價值）：`hello-world`、`bird-watcher`、`lucians-luscious-lasagna`。repo 只保留 ROADMAP 內的題目

## Phase A：面試常見觀念（2026-12-17 依 [INTERVIEW.md](INTERVIEW.md) 定稿）

每題後面括號裡是 INTERVIEW.md 的題號：做這一題時，順便準備這些面試題。標「新增」的是定稿時依題庫加入的。

### A1. Type system 與 memory
- [ ] `land-grab-in-space`：struct、value type vs reference type（2.1, 2.2, 2.3, 2.11）
- [ ] `secure-munchester-united`：casting、`is` / `as`、pattern（2.5）
- [ ] `building-telemetry`：`ref` / `out` / `params`（3.3）— 新增
- [ ] `hyper-optimized-telemetry`：integral numbers、byte 表示（2.13）
- [ ] `hyperinflation-hits-hyperia`：overflow、`checked` / `unchecked`（2.13）
- [ ] `interest-is-interesting`：`decimal` vs `double`、loops（2.13）— 新增
- [ ] `logs-logs-logs`：enum（2.9）— 新增
- [ ] `attack-of-the-trolls`：`[Flags]` enum、attributes（2.9, 11.2）— 新增

### A2. OOP 與 type design
- [ ] `wizards-and-warriors`：inheritance、`virtual` / `override` / `abstract`（4.1, 4.2, 4.5, 4.6, 4.7）
- [ ] `remote-control-competition`：interface、`IComparable<T>`、ordering（4.1, 4.9）
- [ ] `remote-control-cleanup`：nested types、access modifiers（4.4, 4.11）
- [ ] `wizards-and-warriors-2`：method overloading、named / optional parameters（4.2, 3.17）
- [ ] `hyperia-forex`：operator overloading（4.10）
- [ ] `weighing-machine`：properties（3.4）
- [ ] `developer-privileges`：object initializers（3.14）
- [ ] `the-weather-in-deather`：expression-bodied members、switch expressions、throw expressions（3.16, 2.5）— 新增
- [ ] `red-vs-blue-darwin-style`：namespaces（3.12）— 新增

### A3. Equality 與 immutability
- [ ] `faceid-2`：`Equals` / `GetHashCode`、`HashSet<T>`（2.6, 2.12, 5.6）
- [ ] `authentication-system`：`const` / `readonly`、defensive copying、readonly collections（3.2, 2.10, 5.5, 5.8）

### A4. Null、exception、resource
- [ ] `tim-from-marketing`：nullable reference types（2.4）
- [ ] `calculator-conundrum`：exceptions（8.1, 8.2）
- [ ] `instruments-of-texas`：custom exceptions、exception filters（`when`）（8.3, 8.4）
- [ ] `object-relational-mapping`：`IDisposable`、resource cleanup（9.1）
- [ ] `orm-in-one-go`：`using`、resource lifetime（9.2）

### A5. Collections、generics、extension methods
- [ ] `tracks-on-tracks-on-tracks`：generic types、`List<T>`（5.1, 5.2）
- [ ] `international-calling-connoisseur`：`Dictionary<TKey, TValue>`（5.3）
- [ ] `log-analysis`：extension methods（3.1, 4.8）

### A6. String 與 date / time
- [ ] `squeaky-clean`：`char`、`StringBuilder`（12.1）
- [ ] `high-school-sweethearts`：string formatting、verbatim strings（12.5）— 新增
- [ ] `booking-up-for-beauty`：`DateTime` 的 parsing 與 formatting（12.8）— 新增
- [ ] `beauty-salon-goes-global`：`DateTimeOffset`、`TimeZoneInfo`（12.8）
- [ ] `parsing-log-files`：regular expressions（12.9）

### A7. 補缺口的 practice 題（Exercism 沒有對應的 concept 題）
- [ ] `accumulate`（2）、`strain`（3）：lambda、generic method、`IEnumerable<T>` / `yield`，也就是 LINQ 的底層原理（6.1, 7.1, 7.3, 7.4, 5.1）
- [ ] `bank-account`（4）：thread safety、`lock`（10.4）
- [ ] `parallel-letter-frequency`（5）：`Task` / `Parallel`、concurrent collections（10.2, 10.3, 10.11, 8.5）
- [ ] `react`（9）：event、delegate（7.5）

### A8. 問答（INTERVIEW.md 練習欄標「問答」的 40 題）

Exercism 練不到的觀念題，由 Claude 出題、使用者回答，兩層評分：先確認標準答案有沒有講全（送分），再補陷阱與實務（加分）。依層級進行，可以穿插在 Exercism 題之間；一層全部練完才勾選。

- [ ] 第 1 層（6 題）：1.1, 1.2, 2.2, 7.2, 9.3, 11.1
- [ ] 第 2 層（16 題）：1.3, 1.4, 1.5, 1.7, 2.7, 3.13, 3.15, 4.3, 6.3, 6.4, 9.4, 9.6, 9.7, 9.8, 10.5, 11.3
- [ ] 第 3 層（18 題）：1.6, 2.8, 3.10, 3.11, 3.18, 5.9, 6.6, 6.7, 6.8, 6.10, 6.12, 9.5, 10.6, 10.8, 10.10, 10.14, 12.2, 12.6

練習欄標 `App` 的 Part I 題目，以及 Part II 全部，留給 Application 練習。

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
