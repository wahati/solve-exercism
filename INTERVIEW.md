# C# / .NET 面試題庫

整理自 `refs/` 的面試題文章（英文 4 個網站、中文 3 個網站）：去除重複、分類、排序。**Part I**（C# 與 .NET 核心）是 Phase A 的範圍依據，見 [ROADMAP.md](ROADMAP.md)；**Part II**（ASP.NET Core、EF Core、架構、production）與 Exercism 無關，屬於 Application 練習的範圍，先列出供參考。

## 來源

`refs/` 是這些文章的全文轉存，只存在本機（已加入 `.gitignore`，避免把別人的文章轉載到 GitHub）；要看原文請用下表的連結，題號（例如 `CSC#21`）對應原文的題目編號。

| 代號 | 來源 | 日期 | 題數 | 特色 |
|---|---|---|---|---|
| CSC | [C# Corner: C# Interview Questions](https://www.c-sharpcorner.com/article/C-Sharp-interview-questions) | 2015 起，持續更新 | 50 | 偏語言基礎，部分內容過時（見文末） |
| ZTM | [ZeroToMastery: .NET Interview Questions](https://zerotomastery.io/blog/dot-NET-interview-questions/) | 2026-06 | 32 | runtime、async、ASP.NET Core、performance |
| GfG | [GeeksforGeeks: C# Interview Questions](https://www.geeksforgeeks.org/c-sharp/c-sharp-interview-questions/) | 2026-09 | 65 | 範圍最廣，偏基礎 |
| CWM | [CodeWithMukesh](https://codewithmukesh.com/) 系列（同一作者，7 篇，見下表） | 2026-03 ～ 2026-08 | 220 | 情境題為主，偏 Web API、資料庫、系統設計，每題標有難度 |

中文來源（`refs/zh-tw/`）：

| 代號 | 來源 | 日期 | 題數 | 特色 |
|---|---|---|---|---|
| ACHI | [JOBDAREN 工作達人：50 個 C# 工作面試常見問題](https://job.achi.idv.tw/2020/11/26/most-asked-c-interview-questions/) | 2020-11 | 50 | **CSC 舊版的中文翻譯**，50 題一一對應（ACHI#n = CSC#n），沒有新題目 |
| SDWH | [sdwh.dev：C# Junior Developer 面試問題集](https://sdwh.dev/posts/2021/06/CSharp-Interview-Questions/) | 2021-06 | 37 | 個人筆記，Junior 等級的語法題，答案簡短（題號依文章中的順序編） |
| SNS | [softnshare：.NET / C# 面試問題及答案](https://softnshare.com/csharp-interview-questions-answers/) | 2024-04 | 191 | Udemy 課程大綱的機器翻譯，**只有題目沒有答案**；集中在 OOP、SOLID、stack / heap、GC、design patterns |

CWM 的 7 篇（題號前綴）：

| 前綴 | 文章 | 題數 |
|---|---|---|
| ASP | 30 ASP.NET Core Interview Questions（internals） | 30 |
| API | 45 .NET Web API Interview Questions | 45 |
| EF | 30 EF Core Interview Questions | 30 |
| LINQ | 30 LINQ Interview Questions | 30 |
| SR | 35 Senior .NET Developer Interview Questions | 35 |
| MS | 30 .NET Microservices Interview Questions | 30 |
| HUB | .NET Interview Questions: The 2026 Guide（總覽，題目多與其他篇重疊） | 20 |

- API#1、MS#5 的標題在轉存時遺失，依內文推回（標「推測」）。
- 同系列的 C# Language、Async & Multithreading、System Design、SQL Server、Docker & DevOps 專文在 HUB 中標示為 Coming soon，尚未發布。前兩篇發布後最值得補進來，可以補上 CWM 目前缺少的核心語法題。

## 整理方式

- 645 題（英文 367、中文 278）→ 213 題，再加上 14 題補充 = **227 題**（Part I 116 題、Part II 111 題）。核心觀念相同就合併，例如 CSC#21「early vs late binding」的內容其實是 overloading vs overriding，併入 4.2。
- **頻率**：出現在幾個「英文網站」（CSC、ZTM、GfG、CWM），最多 ★★★★。CWM 7 篇是同一位作者，只算一個來源；同一網站重複出現只算一次。只出現在中文來源的題目，頻率標「—」。
- **補充**：所有來源都沒有、但我判斷面試常考的題目，來源欄標「補充」並附 Microsoft Learn 官方文件連結作為依據（見文末）。
- **中文**：這題是否也出現在中文來源。台灣的面試官很可能直接拿中文題庫出題，所以「中文」欄有值的題目被問到的機會更高。CSC 的題目一律標 ACHI（因為 50 題都有中文版）。
- **難度**：CWM 作者標的 J（Junior）/ M（Mid）/ S（Senior）；合併多題時寫範圍（例如 M–S）。其他來源沒有標難度，以「—」表示。
- **排序**：類別依學習順序，類別內依頻率。
- **考點**：面試官想聽到的重點與常見陷阱。依你的策略，先講完「送分」的標準答案，再補陷阱與實務，拉開差距。
- **練習**（只有 Part I）：對應的 Exercism 題目（`A1` 等是 ROADMAP 的分區；標「不在 ROADMAP」的是建議新增的）。`問答` = Exercism 沒有對應題目，用問答練習；`App` = 適合在 Application 練習中體會。

## 優先清單

**★★★★ 四個來源都有（3 題）**：2.2 boxing / unboxing｜3.1 extension methods｜6.1 LINQ 與 deferred execution

**★★★ 三個來源（14 題）**：1.1 C# 與 .NET｜1.2 managed vs unmanaged code｜2.1 value type vs reference type｜2.3 class vs struct vs record｜4.1 interface vs abstract class｜5.1 generics｜6.2 `IEnumerable` vs `IQueryable`｜7.1 delegate｜7.2 multicast delegate｜9.1 `Dispose()` vs `Finalize()`｜9.3 garbage collection｜10.1 `async` / `await`｜10.2 `Thread` vs `Task`｜11.1 reflection

**中英文來源都有**：上面 17 題中，除了 10.1 `async` / `await` 之外，其餘 16 題中文來源也都有。中文來源完全沒有 async 題（它們是 2020–2021 年的文章與舊課程），所以台灣用中文題庫的面試官可能不會問，但現代 .NET 的面試一定會問。

**中文來源最集中的主題**（SNS 的 191 題大多落在這裡，是台灣「考試型」題目的重點）：4.1 abstract class vs interface 的細節（「抽象方法是 virtual 嗎」「可以建立 interface 的 instance 嗎」）｜4.2 polymorphism｜4.5 parent / child constructor 的執行順序｜4.7 shadowing（method hiding）vs overriding｜2.11 stack vs heap｜9.x GC 與 memory leak｜17.2 SOLID｜17.7 IoC / DI｜17.1 / 17.9 Singleton 與 factory patterns

**CWM 作者在多篇重複問的題目**（同一作者反覆強調，代表他認為實務上很重要）：15.5 N+1 query（4 篇）｜15.7 `AsNoTracking()`（4 篇）｜17.6 monolith vs microservices（3 篇）｜13.12 captive dependency（3 篇）｜13.6 middleware 順序（3 篇）｜17.5 CQRS（3 篇）

## 準備順序

227 題不需要每題都準備到一樣深。Part I 依優先度分成三層，Part II 依應徵的職缺挑選：

| 層級 | 題數 | 條件 | 準備到什麼程度 |
|---|---|---|---|
| 第 1 層 | 17 | ★★★ 以上（幾乎必考） | 能流暢講完標準答案（送分），再補一兩個陷阱或實務經驗（加分） |
| 第 2 層 | 57 | ★★，或中文來源也有（台灣面試官很可能問） | 標準答案講得完整 |
| 第 3 層 | 42 | 其餘（只有單一英文來源，或補充題） | 知道重點 |

- **第 1 層**：1.1, 1.2, 2.1, 2.2, 2.3, 3.1, 4.1, 5.1, 6.1, 6.2, 7.1, 7.2, 9.1, 9.3, 10.1, 10.2, 11.1
- **第 2 層**：1.3, 1.4, 1.5, 1.7, 2.4, 2.5, 2.6, 2.7, 2.9, 2.10, 2.11, 3.2, 3.3, 3.4, 3.5, 3.8, 3.9, 3.12, 3.13, 3.14, 3.15, 3.16, 3.17, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 4.10, 4.11, 5.2, 5.3, 5.4, 5.5, 6.3, 6.4, 7.3, 7.5, 8.1, 8.2, 8.3, 9.2, 9.4, 9.6, 9.7, 9.8, 10.3, 10.4, 10.5, 11.3, 11.4, 12.1, 12.3, 12.5
- **第 3 層**：1.6, 2.8, 2.12, 2.13, 3.6, 3.7, 3.10, 3.11, 3.18, 5.6, 5.7, 5.8, 5.9, 6.5, 6.6, 6.7, 6.8, 6.9, 6.10, 6.11, 6.12, 6.13, 7.4, 8.4, 8.5, 9.5, 10.6, 10.7, 10.8, 10.9, 10.10, 10.11, 10.12, 10.13, 10.14, 11.2, 12.2, 12.4, 12.6, 12.7, 12.8, 12.9
- **Part II**：先準備 ★★ 的 7 題（13.5, 13.11, 13.20, 13.21, 17.1, 17.3, 17.6）；後端 / Web API 職缺接著準備 13（ASP.NET Core）與 15（EF Core）；資深職缺再加上難度 S 的情境題（16、18、20、21），這些沒有標準答案，練的是判斷與表達。

練習方式：

- **Exercism**：練習欄有 ROADMAP 分區（A1–A7、B1–B3）的題目，寫程式時自然會練到。
- **問答**：練習欄標「問答」的 40 題（ROADMAP A9），由 Claude 依層級出題。評分分兩層：先確認標準答案有沒有講全（送分），再補陷阱與實務（加分）。
- **題庫以外**（不是 junior 的面試，這部分的比重往往更大）：自己的專案經歷（面試官會一路追問細節）、現場寫程式（LeetCode 類型）、system design 的實際演練、職缺特定的技術棧（例如 Azure、SQL Server 調校）。依職缺另外準備。

---

# Part I：C# 與 .NET 核心（Phase A 範圍）

## 1. .NET platform 與 runtime

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 1.1 | C# 與 .NET 是什麼、兩者的關係、程式如何執行 | ★★★ | — | CSC#1, ZTM#1, GfG#1, GfG#2 | ACHI, SNS#1 | C# 是語言，.NET 是 runtime + BCL + SDK；C# compile 成 IL，執行時由 CLR 的 JIT 轉成 native code；cross-platform | 問答 |
| 1.2 | managed code vs unmanaged code | ★★★ | — | CSC#3, ZTM#5, GfG#5 | ACHI, SNS#9, SNS#11, SNS#131, SNS#132 | managed code 由 CLR 管理 memory、type safety、exception；unmanaged code 是 native code（P/Invoke、COM），資源要自己釋放（補充：`SafeHandle`、`IDisposable`） | 問答 |
| 1.3 | CLR 是什麼、負責哪些事 | ★★ | — | ZTM#2, GfG#3 | SNS#8 | JIT、GC、type safety、exception handling、thread 管理 | 問答 |
| 1.4 | IL（CIL / MSIL）與 JIT compilation | ★★ | — | ZTM#4, GfG#4 | SNS#3–7 | 與語言無關的中介碼，讓多種 .NET 語言互通；JIT 在 runtime 編譯（補充：tiered compilation、ReadyToRun） | 問答 |
| 1.5 | .NET Framework vs .NET Core vs 現代 .NET | ★ | — | ZTM#3 | SNS#2 | Windows-only vs cross-platform；.NET 5 起統一；LTS / STS 發布節奏 | 問答 |
| 1.6 | Native AOT | ★ | — | ZTM#28 | — | compile time 就產生 native 執行檔，啟動快、體積小；限制：reflection、動態產生程式碼、trimming | 問答 |
| 1.7 | CTS 與 CLS 是什麼 | — | — | — | SNS#12, SNS#13 | CTS（Common Type System）定義所有 .NET 語言共用的 type 規則；CLS（Common Language Specification）是跨語言互通的最小子集（例如 public member 不能只靠大小寫區分）；讓多種語言共用 BCL 的基礎 | 問答 |

## 2. Type system

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 2.1 | value type vs reference type | ★★★ | — | CSC#41, ZTM#7, GfG#6 | ACHI, SNS#15, SNS#113, SNS#115 | copy 語意（複製值 vs 複製 reference）、default value、能否為 null。陷阱：不要只答「value type 在 stack」，它存在宣告的位置（local variable 在 stack，class 的 field 隨物件在 heap） | A1 `land-grab-in-space` |
| 2.2 | boxing / unboxing | ★★★★ | M | CSC#4, CSC#19, ZTM#18, GfG#8, HUB#2 | ACHI, SNS#16, SNS#17, SNS#116–119 | value type 轉 `object` / interface 時會在 heap allocate；隱藏的 boxing（non-generic collection、struct 轉 interface）；增加 GC 壓力；generics 可避免 | A1 `land-grab-in-space`、問答 |
| 2.3 | class vs struct vs record | ★★★ | M | CSC#5, ZTM#8, HUB#1, API#41 | ACHI | reference 語意 vs value 語意；struct 不能繼承；record 提供 value equality、`with` expression；`record struct`；record 適合當 DTO；struct 適用於小而 immutable 的資料 | A1 `land-grab-in-space` |
| 2.4 | nullable value types 與 nullable reference types | ★★ | — | CSC#34, GfG#52 | ACHI | `Nullable<T>`、`??`、`?.`；NRT 只是 compile-time 分析，runtime 不檢查 | A4 `tim-from-marketing` |
| 2.5 | type checking 與 casting：`is` / `as` / cast / pattern matching | ★★ | — | CSC#33, GfG#53, GfG#54 | ACHI, SNS#18, SNS#19 | `as` 失敗回傳 null，cast 失敗丟 `InvalidCastException`；`as` 只能用於 reference / nullable type；type、property、relational、list patterns | A1 `secure-munchester-united`、`the-weather-in-deather`（不在 ROADMAP） |
| 2.6 | `==` vs `Equals()` | ★★ | — | CSC#32, GfG#55 | ACHI | reference equality vs value equality；operator overloading；`string` 的特例；補充：override `Equals` 必須同時 override `GetHashCode` | A3 `faceid-2` |
| 2.7 | anonymous types | ★★ | — | CSC#46, GfG#43 | ACHI | compiler 產生的 immutable class，value-based equality；用於 LINQ projection；不能當 method 的 return type（現在多改用 tuple / record） | 問答 |
| 2.8 | `var` vs `dynamic` vs explicit type | ★ | — | GfG#7 | — | `var` 是 compile-time type inference，仍是 static typing；`dynamic` 在 runtime 才 binding（DLR），沒有 compile-time 檢查 | 問答 |
| 2.9 | enum | ★ | — | CSC#7 | ACHI, SDWH#28 | underlying type 是整數；`[Flags]` 與 bitwise operation；任意整數都能 cast 成 enum（補充：`Enum.IsDefined` 驗證） | `logs-logs-logs`、`attack-of-the-trolls`（不在 ROADMAP） |
| 2.10 | immutability：什麼是 immutable、好處是什麼 | — | — | — | SDWH#33 | 建立後狀態不能改變；`string` 是 immutable；C# 的工具：`readonly` field、`init` accessor、record 的 `with`、`readonly struct`、immutable collections；好處：thread-safe、可安全共用、容易推理 | A3 `authentication-system` |
| 2.11 | stack vs heap：各放什麼、誰負責釋放、一個 app 有幾個 stack / heap、`string` 與 struct 配置在哪裡 | — | — | — | SNS#14, SNS#106–112, SNS#120–126 | 每個 thread 有自己的 stack（LIFO，method 結束時自動釋放）；managed heap 由整個 process 共用、由 GC 管理（Server GC 會分成每個 core 一個 heap）；`string` 是 reference type，配置在 heap；struct 依宣告位置（local 在 stack，作為 class 的 field 或被 boxing 時在 heap）；陷阱同 2.1：不要把「value type = stack」當成規則 | A1 `land-grab-in-space` |
| 2.12 | `Equals` / `GetHashCode` 的契約；`IEquatable<T>` | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/csharp/programming-guide/statements-expressions-operators/how-to-define-value-equality-for-a-type) | — | 相等的物件必須有相同的 hash code（反之不必）；物件放進 `Dictionary` / `HashSet` 之後，參與 hash 的欄位不能再改（mutable key 陷阱）；struct implement `IEquatable<T>` 可避免 boxing；`HashCode.Combine`；record 會自動產生 | A3 `faceid-2` |
| 2.13 | numeric types：`decimal` vs `double` vs `float`；integer overflow（`checked` / `unchecked`） | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/floating-point-numeric-types) | — | `double` 是 binary floating point（`0.1 + 0.2 != 0.3`），不能用 `==` 比較；金額用 `decimal`（十進位，較慢）；integer 運算預設 unchecked，overflow 時會 wrap around 而不是丟 exception，需要時用 `checked`（[checked / unchecked](https://learn.microsoft.com/dotnet/csharp/language-reference/statements/checked-and-unchecked)） | A1 `hyperinflation-hits-hyperia`、`hyper-optimized-telemetry`、`interest-is-interesting`（不在 ROADMAP） |

## 3. 語言基礎與 type members

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 3.1 | extension methods | ★★★★ | M | CSC#13, ZTM#16, GfG#42, LINQ#4 | ACHI | static class + `this` parameter 的語法糖；不能存取 private member；instance method 優先；LINQ 就是一組 extension methods + lambda | A5 `log-analysis` |
| 3.2 | `const` vs `readonly` | ★★ | — | CSC#9, GfG#9 | ACHI, SDWH#17–19 | `const` 是 compile-time 常數，會被 inline 到呼叫端（陷阱：跨 assembly 改值，呼叫端要重新 compile）；`readonly` 在 constructor 指定；`static readonly` | A3 `authentication-system` |
| 3.3 | parameter passing：value / `ref` / `out` / `in` / `params` | ★★ | — | CSC#10, GfG#10 | ACHI, SDWH#21–23, SDWH#30–32, SNS#27, SNS#114 | reference type「pass by value」傳的是 reference 的 copy；`out` 在 method 內必須指定；`in` 是唯讀 reference（大型 struct） | `building-telemetry`（不在 ROADMAP） |
| 3.4 | properties | ★★ | — | CSC#12, GfG#20 | ACHI, SDWH#7, SDWH#8, SDWH#20, SDWH#35 | encapsulation、auto-property、`init`、computed property；property vs field | A2 `weighing-machine` |
| 3.5 | `break` vs `continue` vs `return` | ★★ | — | CSC#8, GfG#14 | ACHI | 跳出 loop / 跳過本次 / 離開 method | — |
| 3.6 | `for` vs `foreach` | ★ | — | GfG#13 | — | `foreach` 透過 `GetEnumerator()`；iteration 中修改 collection 會丟 exception | — |
| 3.7 | recursion | ★ | — | GfG#12 | — | base case、stack overflow；C# compiler 不保證 tail call optimization，深度大時改成 iteration | B1 `binary-search` |
| 3.8 | indexers | ★ | — | CSC#30 | ACHI | `this[int index]`，讓物件像 array 一樣存取 | — |
| 3.9 | partial classes | ★ | — | CSC#18 | ACHI, SNS#78, SNS#79 | 拆到多個檔案；用途：designer / source generator 產生的程式碼；partial methods | — |
| 3.10 | primary constructors（C# 12） | ★ | M | API#40 | — | class 的 primary constructor parameter 不是 readonly field，會被 capture 且可被修改；和 record 的 positional parameters（會產生 property）不同；常用於 DI | 問答 |
| 3.11 | `field` keyword（C# 14） | ★ | S | API#45 | — | 在 property accessor 中存取 compiler 產生的 backing field，不用手動宣告；適合在 setter 加驗證 | 問答 |
| 3.12 | namespace 的用途 | — | — | — | SDWH#9 | 組織程式碼、避免名稱衝突；`using` directive 與 alias；file-scoped namespace（C# 10）；global using | `red-vs-blue-darwin-style`（不在 ROADMAP） |
| 3.13 | lazy initialization（`Lazy<T>`） | — | — | — | SDWH#14 | 第一次使用時才建立物件；手寫 null 檢查不是 thread-safe，`Lazy<T>` 預設 thread-safe；別和 EF Core 的 lazy loading（15.4）搞混 | 問答 |
| 3.14 | object initializers | — | — | — | SDWH#15 | `new Person { Name = "x" }` 是先呼叫 constructor 再逐一設定 property；搭配 `init` / `required`（C# 11）確保必填 | A2 `developer-privileges` |
| 3.15 | method chaining（fluent interface） | — | — | — | SDWH#25 | method 回傳 `this`（或新物件）讓呼叫可以串接；例子：LINQ、`StringBuilder`、ASP.NET Core 的 builder | 問答 |
| 3.16 | expression-bodied members | — | — | — | SDWH#26 | `=>` 寫法，適用於只有單一 expression 的 method、property、constructor；只是語法糖，不影響 performance | `the-weather-in-deather`（不在 ROADMAP） |
| 3.17 | named arguments 與 optional parameters | — | — | — | SDWH#27, SDWH#29 | optional parameter 的預設值必須是 compile-time 常數，會被編譯進呼叫端（和 `const` 一樣有跨 assembly 的版本問題）；named arguments 提高可讀性、可跳過 optional parameter；和 overloading 的取捨 | A2 `wizards-and-warriors-2` |
| 3.18 | 近期 C# 版本的重點功能（C# 9–14），你實際用過哪些 | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/csharp/whats-new/csharp-version-history) | — | C# 9：record、`init`；C# 10：global using、file-scoped namespace、`record struct`；C# 11：`required`、raw string literals、list patterns、generic math（static abstract interface members）；C# 12：primary constructors、collection expressions；C# 13：`params` collections、`System.Threading.Lock`；C# 14：`field` keyword、extension members、null-conditional assignment。面試時挑 2–3 個實際用過的，說明解決了什麼問題 | 問答 |

## 4. OOP 與 type design

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 4.1 | interface vs abstract class，何時用哪個 | ★★★ | — | CSC#6, ZTM#9, GfG#23, GfG#24 | ACHI, SNS#30, SNS#50–59, SNS#61–63 | 可 implement 多個 interface vs 只能繼承一個 class；abstract class 可有 state 與 constructor；C# 8 的 default interface methods 讓界線變模糊；「is-a」vs「can-do」 | A2 `wizards-and-warriors`、`remote-control-competition` |
| 4.2 | polymorphism：overloading（compile-time / early binding）vs overriding（runtime / late binding） | ★★ | — | CSC#21, CSC#35, GfG#11, GfG#25 | ACHI, SDWH#24, SNS#43–48 | overload 以 parameter signature 區分，return type 不算；override 需要 `virtual` / `abstract` | A2 `wizards-and-warriors`、`wizards-and-warriors-2` |
| 4.3 | class vs object、OOP 四大支柱 | ★★ | — | CSC#2, GfG#17, GfG#22 | ACHI, SDWH#3, SDWH#4, SDWH#16, SNS#37–41 | encapsulation、abstraction、inheritance、polymorphism，各舉一個 C# 的例子 | 問答 |
| 4.4 | access modifiers | ★★ | — | CSC#38, GfG#21 | ACHI | 陷阱：`protected internal`（protected **或** internal）vs `private protected`（protected **且**同 assembly） | A2 `remote-control-cleanup` |
| 4.5 | constructor：overloading、chaining（`this(...)` / `base(...)`）、static constructor | ★★ | — | CSC#25, GfG#18, GfG#19, GfG#29 | ACHI, SDWH#6, SNS#64–68 | static constructor 只執行一次，CLR 保證 thread-safe，但執行時機無法控制 | A2 `wizards-and-warriors` |
| 4.6 | `this` 與 `base`（static method 能不能用 `this`） | ★★ | — | CSC#11, GfG#26, GfG#27 | ACHI | static method 沒有 instance，不能用 `this`；`base` 呼叫 parent class 的實作或 constructor | A2 `wizards-and-warriors` |
| 4.7 | `virtual` / `override` / `sealed`（以及用 `new` 隱藏） | ★ | — | CSC#17, CSC#39 | ACHI, SNS#42, SNS#69–74 | 陷阱：`new` 是 hiding 不是 overriding，透過 parent type 呼叫時會執行 parent 的版本；`sealed` 禁止繼承或再 override | A2 `wizards-and-warriors` |
| 4.8 | static class，何時使用 | ★ | — | GfG#28 | SDWH#10–12, SNS#156, SNS#157 | 不能 instantiate、不能繼承；放 utility 與 extension methods；和 singleton 的差異 | A5 `log-analysis` |
| 4.9 | explicit interface implementation（多個 interface 有同名 method） | ★ | — | CSC#23 | ACHI | `IFoo.Method()` 寫法，只能透過 interface type 呼叫 | A2 `remote-control-competition` |
| 4.10 | operator overloading | — | — | — | SNS#49 | `public static T operator +(T a, T b)`；成對規則（定義 `==` 就必須定義 `!=`，並應同時 override `Equals` / `GetHashCode`）；只在語意直覺時使用 | A2 `hyperia-forex` |
| 4.11 | nested classes：何時使用、能否存取外部 class 的成員、可用哪些 access modifiers | — | — | — | SNS#75–77 | 可以存取外部 class 的 private member，但存取 instance member 需要外部 class 的 instance；預設 access modifier 是 private；適合只給外部 class 使用的輔助 type | A2 `remote-control-cleanup` |

## 5. Collections 與 generics

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 5.1 | generics 是什麼、為什麼用 | ★★★ | — | CSC#37, ZTM#13, GfG#31 | ACHI, SNS#22 | type safety、避免 boxing、reuse；constraints（`where T : class, new()` 等）；補充：covariance / contravariance（`IEnumerable<out T>`） | A5 `tracks-on-tracks-on-tracks`、A7 `accumulate` / `strain`、B2 `linked-list` |
| 5.2 | array vs `List<T>` vs `ArrayList` | ★★ | — | CSC#40, GfG#15, GfG#32 | ACHI, SNS#20, SNS#21 | 固定大小 vs 動態成長（capacity 加倍）；`ArrayList` 是 non-generic、有 boxing，屬於 legacy，新程式不該用 | A5 `tracks-on-tracks-on-tracks` |
| 5.3 | `Dictionary<TKey, TValue>` vs `Hashtable` | ★★ | — | CSC#47, GfG#33 | ACHI | generic vs `object`；平均 O(1)；hash collision；key 的 `GetHashCode` 必須穩定；`TryGetValue` | A5 `international-calling-connoisseur` |
| 5.4 | array 的種類：一維、multidimensional、jagged | ★ | — | CSC#24, CSC#44 | ACHI | `int[,]` vs `int[][]`；jagged array 每列長度可不同 | — |
| 5.5 | `Array.CopyTo()` vs `Array.Clone()` | ★ | — | CSC#26 | ACHI | 兩者都是 shallow copy（`Clone` 建立新 array，`CopyTo` 複製到既有 array）；deep copy 要自己做 | A3 `authentication-system` |
| 5.6 | 何時用 `HashSet<T>` | ★ | — | GfG#34 | — | 唯一性、O(1) `Contains`、set operations（`UnionWith`、`IntersectWith`） | A3 `faceid-2`、B1 `isogram` |
| 5.7 | `Stack<T>` 與 `Queue<T>` | ★ | — | GfG#35 | — | LIFO vs FIFO 的使用情境 | B2 `circular-buffer` |
| 5.8 | collection interface 怎麼選：`IEnumerable<T>` / `ICollection<T>` / `IList<T>` / `IReadOnlyList<T>`；public API 該回傳什麼 | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/design-guidelines/guidelines-for-collections) | — | parameter 接受「夠用的最一般」type；回傳值用 read-only 的抽象（`IReadOnlyList<T>` / `IReadOnlyCollection<T>`），避免呼叫端改到內部資料，也避免 `IEnumerable<T>` 被 multiple enumeration；Framework Design Guidelines：public API 不要用 `List<T>` / `ArrayList`；不要回傳 mutable 的內部 list（defensive copy） | A3 `authentication-system` |
| 5.9 | covariance 與 contravariance（`out T` / `in T`） | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/generics/covariance-and-contravariance) | — | `IEnumerable<string>` 可以當 `IEnumerable<object>` 用（`out`，covariant）；`Action<object>` 可以當 `Action<string>` 用（`in`，contravariant）；只適用於 interface 與 delegate，且只對 reference type 有效；陷阱：array 的 covariance 不安全，寫入時可能丟 `ArrayTypeMismatchException` | 問答 |

## 6. LINQ 與 IEnumerable

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 6.1 | LINQ 是什麼、如何運作、deferred vs immediate execution | ★★★★ | J–M | CSC#48, ZTM#14, GfG#39, LINQ#1, LINQ#3, LINQ#6, LINQ#7, HUB#6 | ACHI | LINQ providers（Objects、EF Core）；deferral 由 iterator（`yield`）實作；`ToList()` / `Count()` / `First()` 會立即執行，`Where` / `Select` 保持 lazy；陷阱：multiple enumeration | A7 `accumulate`、`strain` |
| 6.2 | `IEnumerable<T>` vs `IQueryable<T>` vs `List<T>` | ★★★ | M | CSC#20, CSC#22, ZTM#15, LINQ#11, EF#5 | ACHI | in-memory 的 delegate vs expression tree 由 provider 轉成 SQL；在 `IQueryable` 上過濾 vs `ToList()` 後才過濾的 performance 差異 | App（EF Core） |
| 6.3 | query syntax vs method syntax | ★★ | J | GfG#40, LINQ#2 | — | compiler 會把 query syntax 轉成 method call；`join` / `let` 用 query syntax 較好讀 | 問答 |
| 6.4 | 常用 LINQ methods；`First` vs `FirstOrDefault` vs `Single` vs `SingleOrDefault` vs `Find` | ★★ | J | GfG#41, LINQ#16, EF#7 | — | `Where` / `Select` / `GroupBy` / `Any` / `All`；`Single` 在超過一筆時丟 exception；`Find` 會先查 change tracker | 問答 |
| 6.5 | `Select` vs `SelectMany` | ★ | M | LINQ#5 | — | 一對一 projection vs 攤平巢狀 collection | A7 `accumulate` |
| 6.6 | `ToList` vs `ToArray` vs `AsEnumerable`；把 `IEnumerable` 傳來傳去，資料庫被查了兩次 | ★ | J–S | LINQ#8, LINQ#9 | — | `AsEnumerable` 不會執行，只改變後續 operator 的 type；multiple enumeration 每次都重新執行 query；需要時 materialize 一次 | 問答 |
| 6.7 | 「這個 loop 印出什麼？」（closure + deferred execution） | ★ | S | LINQ#10 | — | lambda capture 的是變數不是值；搭配 deferred execution，執行時才讀變數當下的值 | 問答 |
| 6.8 | expression tree；`Func<T>` vs `Expression<Func<T>>`，為何 EF Core 需要後者 | ★ | S | LINQ#12, LINQ#13 | — | `Func` 是 compile 好的 delegate，只能執行；`Expression` 是可被分析的資料結構，provider 才能翻譯成 SQL | 問答 |
| 6.9 | `AsEnumerable` vs `AsQueryable` 的 client / server 邊界；「could not be translated」 | ★ | S | LINQ#14, LINQ#15, EF#6 | — | 呼叫自訂 C# method 時 provider 無法翻譯；可翻譯的部分留在 `IQueryable`，必要時明確切到 client 端（注意資料量） | App（EF Core） |
| 6.10 | `GroupBy`（composite key）、inner / left join、.NET 10 的 join | ★ | M | LINQ#17, LINQ#18, LINQ#19, EF#8 | — | composite key 用 anonymous type；以前 left join 要 `GroupJoin` + `SelectMany` + `DefaultIfEmpty`，.NET 10 新增 `LeftJoin` / `RightJoin` | 問答 |
| 6.11 | `Aggregate`；`Any` vs `All`；為何 `Any()` 比 `Count() > 0` 好 | ★ | M | LINQ#20, LINQ#21 | — | `Any` 找到一筆就停，`Count` 可能列舉全部（`ICollection` 除外）；`All` 在空 collection 回傳 true | A7 `strain` |
| 6.12 | .NET 9 的 `CountBy`、`AggregateBy`、`Index` | ★ | M | LINQ#22, LINQ#23 | — | 取代 `GroupBy` + `Count` 的常見寫法，少一層 grouping allocation；`Index()` 同時取得元素與 index | 問答 |
| 6.13 | 先載入全部再過濾的 bug；什麼時候 LINQ 是錯的工具 | ★ | S | LINQ#24, LINQ#25 | — | 在 `IQueryable` 上過濾；hot path 中 LINQ 的 delegate 與 allocation 成本，手寫 loop / `Span<T>` 更適合 | B1 |

## 7. Delegate、event、lambda

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 7.1 | delegate 是什麼、用途 | ★★★ | — | CSC#16, ZTM#10, GfG#45 | ACHI, SNS#28, SNS#31, SNS#32 | type-safe 的 function pointer；callback、strategy；event 與 LINQ 的基礎 | A7 `strain` |
| 7.2 | multicast delegate | ★★★ | — | CSC#31, ZTM#10, GfG#47 | ACHI, SNS#33 | invocation list；陷阱：有 return value 時只拿到最後一個；其中一個丟 exception 會中斷後面的呼叫 | 問答 |
| 7.3 | `Func` / `Action` / `Predicate` | ★★ | — | ZTM#10, GfG#49 | — | 內建的 generic delegate：有 return value / 沒有 / 回傳 `bool` | A7 `accumulate`、`strain` |
| 7.4 | lambda expressions | ★ | — | GfG#48 | — | anonymous function；closure 會 capture 外部變數，產生額外 allocation（另見 6.7） | A7 `strain` |
| 7.5 | delegate vs event | ★ | — | GfG#46 | SNS#29, SNS#34–36 | event 限制外部只能 `+=` / `-=`，不能直接 invoke 或覆蓋；publisher / subscriber；陷阱：沒取消訂閱造成 memory leak | A7 `react` |

## 8. Exception handling

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 8.1 | `try` / `catch` / `finally`，`finally` 一定會執行嗎 | ★ | — | GfG#36, GfG#37 | SNS#25, SNS#26 | 正常結束、丟出 exception、`return` 時都會執行；例外情況：process 被終止、`StackOverflowException`、`Environment.FailFast` | A4 `calculator-conundrum` |
| 8.2 | 多個 `catch` block 會不會都執行 | ★ | — | CSC#27 | ACHI | 只執行第一個符合的；順序要由具體到一般 | A4 `calculator-conundrum` |
| 8.3 | `throw` vs `throw ex` | ★ | — | CSC#29 | ACHI | `throw ex` 會重設 stack trace，rethrow 要用 `throw;` | A4 `instruments-of-texas` |
| 8.4 | custom exception | ★ | — | GfG#38 | — | 繼承 `Exception`、提供標準的 constructor；何時該自訂；補充：exception filters（`when`） | A4 `instruments-of-texas` |
| 8.5 | `Task.WhenAll` 中多個 task 失敗時拿到什麼 exception；`AggregateException` | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/parallel-programming/exception-handling-task-parallel-library) | — | `await` 只會丟出第一個 exception，其他的要從 `task.Exception.InnerExceptions` 取得；`.Wait()` / `.Result` 會丟 `AggregateException`；沒人觀察的 task exception 會被吞掉（`TaskScheduler.UnobservedTaskException`） | A7 `parallel-letter-frequency` |

> 三個來源的 exception 題都很零星，但實務上很重要。業界做法（guard clause、在最外層統一處理）見 `CLAUDE.md` 的 Optimization Review 規則；ASP.NET Core 的處理方式見 13.8。

## 9. Resource management 與 GC

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 9.1 | `Dispose()` vs `Finalize()`（finalizer / destructor） | ★★★ | — | CSC#14, ZTM#21, GfG#30, GfG#58 | ACHI, SNS#136–140 | deterministic 釋放 vs 由 GC 在不確定的時間呼叫；Dispose pattern；`GC.SuppressFinalize`；有 finalizer 的物件會多活一輪 GC | A4 `object-relational-mapping` |
| 9.2 | `IDisposable` 與 `using` statement | ★★ | — | CSC#43, GfG#44, GfG#57 | ACHI, SNS#141 | `using` 會 compile 成 `try` / `finally`；C# 8 的 using declaration；`IAsyncDisposable` 與 `await using` | A4 `orm-in-one-go` |
| 9.3 | garbage collection 如何運作、對 performance 的影響 | ★★★ | S | ZTM#6, GfG#56, SR#4, SR#5 | SNS#10, SNS#127–130, SNS#133–135 | generations 0 / 1 / 2、mark & compact；LOH（85,000 bytes 以上）只在 Gen 2 回收且預設不 compact（fragmentation）；allocation rate 高時 Gen 0 頻繁觸發也會拉高 p99；減少 allocation 才是根本 | 問答 |
| 9.4 | object pooling | ★ | — | CSC#36 | ACHI | 重用物件以降低 GC 壓力；`ArrayPool<T>`、`ObjectPool<T>` | 問答 |
| 9.5 | Server GC vs Workstation GC；DATAS | ★ | S | SR#2, SR#3 | — | Server GC 每個 core 一個 heap，throughput 高但 memory 用量大；DATAS（.NET 9 起 Server GC 預設啟用）依 live data 調整 heap 大小，對 container 很重要 | 問答 |
| 9.6 | 能否強制執行 GC（`GC.Collect()`），這樣做好嗎 | — | — | — | SNS#142, SNS#143 | 可以但幾乎不該用：會打亂 GC 的自我調整，還會把物件提早升到較老的 generation；例外：benchmark、測試 memory leak | 問答 |
| 9.7 | 有 GC 的 .NET 也會 memory leak 嗎；如何偵測、如何找出根源 | — | — | — | SNS#144–148 | 會：event 沒取消訂閱、static collection 一直累積、cache 沒有上限、沒 dispose 的 unmanaged 資源；用 `dotnet-counters`、`dotnet-gcdump` 或 memory profiler 比較 snapshot 找 GC root（production 情境見 20.1） | 問答 |
| 9.8 | weak reference vs strong reference，何時用 weak reference | — | — | — | SNS#149, SNS#150 | `WeakReference<T>` 不會阻止 GC 回收；用於 cache、避免 event 造成的 memory leak（weak event pattern） | 問答 |

## 10. Concurrency 與 async

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 10.1 | `async` / `await` 是什麼、實際做了什麼 | ★★★ | J | ZTM#11, GfG#61, API#28 | — | `async` 讓 method 可以 `await`；`await` 不阻塞 thread，完成後接續執行；I/O-bound vs CPU-bound | App |
| 10.2 | `Thread` vs `Task` | ★★★ | M | ZTM#25, GfG#60, HUB#5 | SNS#24 | `Thread` 是 OS thread；`Task` 是工作的抽象，跑在 thread pool 上，可組合、可 `await` | A7 `parallel-letter-frequency` |
| 10.3 | multithreading | ★★ | — | CSC#45, GfG#59 | ACHI, SNS#23 | 建立 thread、thread pool、synchronization 與 deadlock 的基本概念 | A7 `parallel-letter-frequency` |
| 10.4 | race condition 與 thread synchronization：`lock` vs `SemaphoreSlim` vs `Interlocked` | ★★ | M | GfG#62, GfG#63, SR#9 | — | `lock` 背後是 `Monitor`；deadlock 的成因；共用計數器用 `Interlocked`；需要 async 等待用 `SemaphoreSlim`；`lock` 內不能 `await` | A7 `bank-account` |
| 10.5 | async / await 的底層原理與常見錯誤 | ★★ | M–S | ZTM#31, HUB#4, API#27, ASP#26 | — | compiler 轉成 state machine，`await` 不會建立新 thread；同一個 request 在 `await` 前後可能在不同 thread 上；`.Result` / `.Wait()` 會阻塞 thread（ASP.NET Core 沒有 `SynchronizationContext`，較不會 deadlock，但會造成 thread pool starvation）；library 使用 `ConfigureAwait(false)` | 問答 |
| 10.6 | `ValueTask` | ★ | — | ZTM#30 | — | 結果常常同步可得時，避免 `Task` 的 allocation；陷阱：不能 `await` 兩次 | 問答 |
| 10.7 | async streams（`IAsyncEnumerable<T>`） | ★ | — | ZTM#22 | — | `await foreach`、`yield return` 搭配 async；逐筆串流處理 | App |
| 10.8 | code review 看到 `async void`，為什麼要指出 | ★ | S | HUB#3 | — | exception 無法被 caller catch，會讓 process crash；無法 `await`；只用於 event handler | 問答 |
| 10.9 | `CancellationToken`，為何每個 async endpoint 都該接收 | ★ | M | API#44 | — | client 斷線時停止無用的工作；一路往下傳給 EF Core / `HttpClient`；`HttpContext.RequestAborted` | App |
| 10.10 | thread pool starvation：CPU 只有 15% 卻 timeout，如何找出 blocking call | ★ | S | SR#7, SR#8 | — | sync-over-async 耗盡 thread pool；用 `dotnet-counters` 看 thread pool queue length，用 `dotnet-stack` / dump 找阻塞的呼叫 | 問答 |
| 10.11 | `ConcurrentDictionary.GetOrAdd` 執行了兩次 factory | ★ | S | SR#10 | — | `GetOrAdd` 不保證 factory 只執行一次；有副作用或很昂貴時用 `Lazy<T>` 包裝 | A7 `parallel-letter-frequency` |
| 10.12 | 三個各 200ms 的獨立 async 操作；呼叫下游 API 500 次而不打垮它 | ★ | S | API#26, SR#11 | — | `Task.WhenAll` 並行執行；限制並行數用 `SemaphoreSlim` 或 `Parallel.ForEachAsync`（`MaxDegreeOfParallelism`），搭配 retry 與 rate limit | App |
| 10.13 | `Channel<T>` 與 producer / consumer | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/core/extensions/channels) | — | bounded vs unbounded；bounded channel 滿了時的策略（`BoundedChannelFullMode`）提供 backpressure；`await foreach` + `ReadAllAsync()`；async 版的 `BlockingCollection`，常搭配 `BackgroundService` 使用 | App |
| 10.14 | `TaskCompletionSource<T>`：把 callback / event 包成 `Task` | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/api/system.threading.tasks.taskcompletionsource-1) | — | `SetResult` / `TrySetResult` / `SetException`；建議加 `TaskCreationOptions.RunContinuationsAsynchronously`，避免 continuation 在呼叫 `SetResult` 的 thread 上同步執行（可能造成 deadlock）；timeout 用 `WaitAsync` | 問答 |

## 11. Reflection、attribute、serialization、I/O

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 11.1 | reflection：用途與 performance | ★★★ | — | CSC#50, ZTM#17, GfG#50 | ACHI | runtime 讀取 type 資訊、動態呼叫；用途：DI container、serializer、test framework；慢且不利於 Native AOT（補充：source generators 是替代方案） | 問答 |
| 11.2 | attributes | ★ | — | GfG#51 | — | metadata 標記，透過 reflection 讀取；自訂 attribute | `attack-of-the-trolls`（不在 ROADMAP） |
| 11.3 | serialization | ★ | — | CSC#42 | ACHI | 現在用 `System.Text.Json`；`BinaryFormatter` 有安全性問題且已被移除（見文末） | 問答 |
| 11.4 | file handling（`System.IO`） | ★ | — | CSC#49 | ACHI | `File` / `Directory` / `Stream`；記得 `using` 釋放；async I/O API | App |

## 12. String、date / time 與 performance

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 | 練習 |
|---|---|---|---|---|---|---|---|
| 12.1 | `string` vs `StringBuilder` | ★★ | — | CSC#15, GfG#16 | ACHI, SDWH#34 | `string` 是 immutable，在 loop 中串接是 O(n²)；少量串接用 interpolation 就好，大量或 loop 中才用 `StringBuilder` | A6 `squeaky-clean` |
| 12.2 | `Span<T>` 與 `Memory<T>` | ★ | — | ZTM#27 | — | `Span<T>` 是 `ref struct`，只能在 stack，不能跨 `await`；不 allocate 就能 slicing；`Memory<T>` 可用於 async | B1 `binary-search`、問答 |
| 12.3 | 如何優化 .NET 應用程式的 performance；API 要 800ms 如何診斷 | ★★ | S | ZTM#26, API#24, SR#20 | — | 先量測再優化；優先順序通常是 I/O 與資料庫 → algorithm → allocation；caching；注意 LINQ overhead | B 全部、App |
| 12.4 | 證明你的改動讓 endpoint 快了三倍；為何 microbenchmark 會騙人 | ★ | S | SR#18, SR#19 | — | BenchmarkDotNet 處理 warmup 與統計；microbenchmark 與真實負載（資料、cache、JIT、GC）不同；用 production metrics 或 load test 驗證 | B 全部 |
| 12.5 | verbatim string literals 與 string interpolation | — | — | — | SDWH#36, SDWH#37 | `@"..."` 不處理跳脫字元（檔案路徑、多行）；`$"..."` interpolation；補充：raw string literals（`"""`，C# 11）、interpolated string handler 讓 logging 等情境避免多餘的 allocation | `high-school-sweethearts`（不在 ROADMAP） |
| 12.6 | string interning | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/api/system.string.intern) | — | string literal 會自動 intern；`string.Intern` 可手動 intern runtime 產生的字串（省 memory，但會存活到 process 結束）；`string` 的 `==` 本來就比較內容，相等比較不需要 interning | 問答 |
| 12.7 | culture-sensitive 的字串比較與格式化：`StringComparison.Ordinal`、`ToUpper()` 的陷阱、`CultureInfo.InvariantCulture` | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/base-types/best-practices-strings) | — | 識別字、key、協定資料用 `Ordinal` / `OrdinalIgnoreCase`；顯示給使用者排序時才用 culture；不指定 culture 的 `ToLower()` / `ToUpper()` 在某些語系會出錯（Turkish I）；機器讀寫的數字與日期用 `InvariantCulture` parse / format（`1,5` vs `1.5`） | B3 `ledger` |
| 12.8 | `DateTime` vs `DateTimeOffset` vs `DateOnly` / `TimeOnly`；time zone 轉換；可測試的時間 | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/datetime/choosing-between-datetime) | — | `DateTime.Kind` 容易混淆；`DateTimeOffset` 帶 offset，代表明確的時間點；儲存用 UTC；`TimeZoneInfo` 處理時區與日光節約時間；`DateOnly` / `TimeOnly`（.NET 6）；用 `TimeProvider`（.NET 8）取代直接呼叫 `DateTime.Now`，才能測試 | A6 `beauty-salon-goes-global`、`booking-up-for-beauty`（不在 ROADMAP） |
| 12.9 | regex 的 performance 與安全：`RegexOptions.Compiled`、source generator、timeout（ReDoS） | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/standard/base-types/best-practices-regex) | — | 建立 `Regex` 有成本，要 cache 成 static instance；`[GeneratedRegex]`（.NET 7，[source generator](https://learn.microsoft.com/dotnet/standard/base-types/regular-expression-source-generators)）；catastrophic backtracking（ReDoS）：設定 match timeout 或用 `RegexOptions.NonBacktracking`；簡單的字串操作不要用 regex | A6 `parsing-log-files` |

---

# Part II：框架、資料、架構（Application 練習範圍，與 Exercism 無關）

## 13. ASP.NET Core

### Hosting 與 request lifecycle

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.1 | `CreateBuilder` 到 `app.Run()` 之間發生什麼；`Build()` 之後註冊 service 為何丟 exception；Generic Host；Kestrel、IIS、reverse proxy | ★ | J–S | ASP#1, ASP#2, ASP#3, ASP#4, API#12 | — | builder 階段組 configuration、logging、DI，`Build()` 後 `IServiceCollection` 變唯讀；Generic Host 讓 web app 與 Worker Service 共用 DI / config / logging / hosted services；Kestrel 才是真正的 web server，IIS / Nginx / YARP 當 reverse proxy，要設定 Forwarded Headers 才拿得到真實的 client IP 與 scheme |
| 13.2 | 一個 request 從 socket 到 endpoint 的完整旅程 | ★ | S | ASP#30 | — | Kestrel 接收 → middleware pipeline → routing 選出 endpoint → model binding、filters → handler → response 反向經過 middleware |
| 13.3 | `HttpContext` 的 lifetime，為何 capture 它是 bug；在 Singleton 裡取得目前的使用者 | ★ | S | ASP#25, ASP#27 | — | 每個 request 一個，request 結束後會被重用；不能存到 field 或在背景工作中使用；`IHttpContextAccessor` 靠 `AsyncLocal`，request 之外是 null；較好的做法是把需要的值（例如 user id）當參數傳入 |
| 13.4 | `BackgroundService` 需要 `DbContext`；shutdown 如何運作 | ★ | S | ASP#29, EF#2 | — | `DbContext` 是 Scoped 且不是 thread-safe，直接注入 Singleton 會變成 captive dependency；用 `IServiceScopeFactory` 為每個工作單位建立 scope；`stoppingToken` 與 `HostOptions.ShutdownTimeout` |

### Middleware 與 filters

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.5 | middleware 是什麼、pipeline 如何執行 request | ★★ | J | ZTM#19, ASP#5 | — | 每個 middleware 決定是否呼叫 `next`；request 往內、response 往外（洋蔥模型） |
| 13.6 | 正確的 middleware 順序，以及為什麼重要 | ★ | M | ASP#6, API#7, HUB#7 | — | exception handling 在最外層 → HTTPS / static files → routing → CORS → authentication → authorization → endpoints；authentication 必須在 authorization 之前；rate limiting 依 policy 放在 routing / auth 之後 |
| 13.7 | `Use` vs `Run` vs `Map`；short-circuit；在 `next()` 之後寫 response 的 bug | ★ | M–S | ASP#7, ASP#8 | — | `Run` 是終端；`Map` 依 path 分支；response 開始送出（headers 已送）之後再修改 headers 會丟 exception |
| 13.8 | exception handling middleware 放在哪裡；.NET 10 的改變 | ★ | S | ASP#9 | — | 放最前面才能包住整個 pipeline；`IExceptionHandler` + ProblemDetails；.NET 10 起已被處理的 exception 不再寫 diagnostic log |
| 13.9 | custom middleware 需要 Scoped service，為何不能從 constructor 注入 | ★ | S | ASP#10 | — | convention-based middleware 只建立一次（等同 Singleton）；改從 `InvokeAsync` 的參數注入，或改用 `IMiddleware`（每個 request 由 container 解析） |
| 13.10 | middleware 還是 filter；filter 的執行順序；action filter vs endpoint filter | ★ | M–S | ASP#20, ASP#21, ASP#22, API#9 | — | middleware 看不到 MVC context（action、model binding 結果），filter 看得到；順序：authorization → resource → model binding → action → exception → result；Minimal API 用 endpoint filters |

### Dependency injection

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.11 | Transient vs Scoped vs Singleton，對 state 與 concurrency 的意義 | ★★ | M | ZTM#12, ASP#11 | — | 每次解析 / 每個 request（scope）/ 整個 app；Singleton 必須 thread-safe；state 放在哪個 lifetime 決定 concurrency 風險 |
| 13.12 | Scoped service 注入 Singleton 會怎樣（captive dependency），container 如何抓到 | ★ | S | ASP#12, API#8, HUB#8 | — | Scoped 被困在 Singleton 裡永久存在，`DbContext` 會被多個 request 共用；Development 環境預設啟用 `ValidateScopes`，解析時會丟 exception |
| 13.13 | 同一個 interface 註冊三次，解析會拿到什麼 | ★ | M | ASP#13, API#10 | — | 單一解析拿最後註冊的（last wins）；`IEnumerable<T>` 拿到全部（依註冊順序）；`TryAdd*` 避免重複註冊 |
| 13.14 | keyed services 解決什麼問題 | ★ | M | ASP#14 | — | .NET 8 起；同一 interface 多個實作依 key 選用（`[FromKeyedServices]`），取代自製的 factory |
| 13.15 | container 建立的 service 由誰、在何時 dispose | ★ | S | ASP#15 | — | container 負責 dispose 它建立的 `IDisposable`：Scoped / Transient 在 scope 結束時，Singleton 在 app 關閉時；陷阱：從 root 解析 disposable Transient 會一直被持有，造成 memory leak；自己 `new` 的不會被 dispose |

### Configuration

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.16 | 兩個 source 設定同一個 key 誰贏；`IOptions` vs `IOptionsSnapshot` vs `IOptionsMonitor`；啟動時驗證設定；environment 如何決定 | ★ | J–S | ASP#16, ASP#17, ASP#18, ASP#19 | — | 後加入的 source 覆蓋先前的（`appsettings.json` → `appsettings.{Environment}.json` → user secrets → environment variables → command line）；Snapshot 是 Scoped、每個 request 重讀；Monitor 是 Singleton、支援變更通知；`ValidateDataAnnotations().ValidateOnStart()`；`ASPNETCORE_ENVIRONMENT` / `DOTNET_ENVIRONMENT` |
| 13.17 | 如何在各環境安全地存放 connection string | ★ | S | API#21 | — | 不進 source control；開發用 user secrets，部署用 environment variables 或 Key Vault + managed identity |

### Model binding 與 endpoints

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.18 | model binding 如何決定 parameter 從哪裡讀；`[FromBody]` / `[FromQuery]` / `[FromRoute]` / `[FromHeader]` | ★ | J–M | ASP#23, API#6 | — | `[ApiController]` 的推斷規則：complex type 來自 body，simple type 來自 route / query；body 只能讀一次 |
| 13.19 | .NET 10 不用 FluentValidation 驗證 Minimal API 的 input | ★ | M | ASP#24 | — | `AddValidation()` + DataAnnotations，透過 endpoint filter 驗證，也支援 record |
| 13.20 | Minimal APIs 是什麼、為何選它而不是 controllers | ★★ | M | ZTM#20, API#42 | — | 直接在 `Program.cs` 或 extension method 定義 endpoint，較輕量；大型專案用 route groups 組織；controllers 適合需要大量 MVC 功能（filters、model binding 慣例）的專案 |

### Security

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.21 | authentication vs authorization | ★★ | J | ZTM#29, API#22 | — | 「你是誰」vs「你能做什麼」；JWT、cookie；policy-based authorization |
| 13.22 | JWT 有效 15 分鐘，使用者的 role 變了，舊 token 仍有 Admin claim；.NET 10 未驗證的 API 呼叫回 401 而不是 redirect | ★ | S | API#19, ASP#28 | — | JWT 是 stateless，無法直接撤銷：縮短有效期 + refresh token、敏感操作在 server 端再查一次、token version / security stamp；.NET 10 的 cookie authentication 對已知的 API endpoint 改回 401 / 403，不再 302 redirect 到登入頁 |
| 13.23 | React SPA 在不同網域呼叫 API 的 CORS 設定 | ★ | M | API#20 | — | 明確列出 origins；`AllowCredentials()` 不能搭配萬用字元 origin；CORS 是 browser 的機制，不是 security 邊界 |
| 13.24 | 防止 mass assignment（over-posting） | ★ | S | API#23 | — | 用專門的 request DTO，不要直接 bind entity |
| 13.25 | 在 .NET API 實作 rate limiting；為 multi-tenant API 設計 rate limiter | ★ | M–S | API#11, HUB#11 | — | 內建 `AddRateLimiter`（fixed window、sliding window、token bucket、concurrency）；依 tenant / user partition；多台機器時需要分散式計數（例如 Redis）；回 429 + `Retry-After` |

### Outbound HTTP

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 13.26 | 如何正確使用 `HttpClient`：socket exhaustion、DNS 變更、`IHttpClientFactory` | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient-guidelines) | — | 每個 request `new HttpClient()` 再 dispose 會耗盡 socket（`TIME_WAIT`）；共用一個 static instance 又會看不到 DNS 變更（要設定 `PooledConnectionLifetime`）；`IHttpClientFactory` 管理 handler 的 lifetime，搭配 typed client；resilience 見 18.12 |

## 14. Web API 設計與 caching

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 14.1 | pagination：offset vs cursor（keyset）；`Skip` / `Take` 在資料量大時的問題（API#1 推測） | ★ | M–S | API#1, LINQ#26 | — | `COUNT(*)` 與大 offset 很慢；keyset 用 `WHERE id > @lastId`；server 端限制 page size 上限；offset 在資料被刪除時會漏筆或重複 |
| 14.2 | POST 建立 resource 並觸發 async 背景工作，回什麼 status code | ★ | M | API#2, HUB#19 | — | resource 同步建立：`201 Created` + `Location`；整個操作排入 queue：`202 Accepted` + 狀態查詢 endpoint |
| 14.3 | PUT vs PATCH；只更新 email 欄位的 partial update 怎麼實作 | ★ | M–S | API#3, HUB#20 | — | PUT 是整體取代（idempotent）；PATCH 用 JSON Patch 或 JSON Merge Patch；用 nullable DTO 時要區分「沒給值」和「設成 null」 |
| 14.4 | query string parameter vs route parameter | ★ | J | API#4 | — | route 識別 resource；query 用於篩選、排序、分頁 |
| 14.5 | 限制 JSON request 最大 1MB | ★ | S | API#5 | — | `[RequestSizeLimit]`、Kestrel 的 `MaxRequestBodySize`；超過回 413 |
| 14.6 | output caching vs response caching vs HybridCache | ★ | M | API#25 | — | response caching 靠 HTTP headers，在 client / CDN；output caching 在 server，支援 tag-based invalidation；HybridCache 是 memory + distributed 兩層，內建 stampede protection |
| 14.7 | 200 個 request 同時打到過期的 cache key（cache stampede） | ★ | S | HUB#16 | — | 同一個 key 只讓一個 request 回源（HybridCache / lock）；提早更新；TTL 加 jitter |
| 14.8 | 什麼時候「加 cache 就好」是錯的答案 | ★ | M | SR#21 | — | 先找根本原因（慢 query、N+1）；invalidation 與一致性的成本；寫多讀少、個人化的資料不適合 cache |

## 15. EF Core 與 data access

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 15.1 | EF Core best practices 總覽 | ★ | — | ZTM#32 | — | `AsNoTracking`、projection、避免 lazy loading、transaction、connection pooling 與 index（細節見下面各題） |
| 15.2 | `DbContext` 的 lifetime 為何重要；`AddDbContext` vs `AddDbContextPool` | ★ | M | EF#1, EF#3 | — | Scoped、unit of work、不是 thread-safe；pooling 重用 instance、降低建立成本，但 instance 會被重設，不能存自訂 state |
| 15.3 | Code-first vs Database-first | ★ | J | EF#4 | — | 依 schema 由誰掌控來選；新專案多用 code-first + migrations |
| 15.4 | lazy / eager / explicit loading，EF Core 的預設是什麼；為何 lazy loading 在 Web API 很危險 | ★ | M–S | EF#9, EF#10 | — | EF Core 預設**不**啟用 lazy loading（需要 Proxies 套件）；lazy loading 容易造成 N+1，serialization 時還會意外觸發大量 query |
| 15.5 | N+1 query：載入 50 張發票卻多跑了 50 個 query，如何提早發現 | ★ | S | API#13, EF#13, LINQ#27, HUB#9 | — | 在 loop 中存取 navigation property；用 `Include` 或 projection 修正；用 logging / interceptor 在開發階段就發現 query 數量異常 |
| 15.6 | `Include` vs projection；`Include` 三個 collection 後資料列爆增；避免 over-fetching | ★ | M–S | EF#11, EF#12, LINQ#30 | — | projection 只取需要的欄位，也不需要 tracking；cartesian explosion 用 `AsSplitQuery()` |
| 15.7 | 何時用 `AsNoTracking()`，代價是什麼 | ★ | M | API#16, EF#15, LINQ#28, HUB#10 | — | 唯讀 query 省下 change tracking 成本；代價：回傳的 entity 不能直接 `SaveChanges`，同一筆資料可能產生多個 instance（需要時用 `AsNoTrackingWithIdentityResolution`） |
| 15.8 | `SaveChanges` 時 EF Core 怎麼知道哪些 property 變了 | ★ | M | EF#22 | — | snapshot change tracking：載入時保存原始值，`DetectChanges` 比對 |
| 15.9 | 測試資料很快、production 卻 timeout；100 筆正常、10 萬筆 timeout | ★ | S | API#17, EF#16 | — | 看實際的 SQL 與 execution plan；缺 index；在資料庫端過濾與分頁；parameter sniffing |
| 15.10 | 處理一百萬筆資料時 out of memory | ★ | S | EF#17 | — | 不要 `ToList()` 全部；用 `AsAsyncEnumerable()` 串流或分批處理；`AsNoTracking`；定期清空 change tracker |
| 15.11 | 如何 async 執行 LINQ query，為何不能直接 `await` 一般的 query | ★ | M | LINQ#29 | — | 用 `ToListAsync()` 等 async materialize 方法；`IQueryable` 本身不是 awaitable，執行發生在 materialize 的時候 |
| 15.12 | compiled queries 什麼時候真的值得用 | ★ | S | EF#14 | — | EF Core 已經有 query cache，只有極高頻的 hot path 才有感 |
| 15.13 | 停用某類別的所有產品、停用 50 萬筆資料的最有效方式；`ExecuteUpdate` / `ExecuteDelete` 的陷阱 | ★ | M–S | API#18, EF#23, EF#24 | — | 直接產生一條 SQL，不載入 entity；陷阱：繞過 change tracker（已載入的 entity 不會更新）、不經過 `SaveChanges`（interceptor、concurrency token 都不會作用） |
| 15.14 | 兩個使用者同時修改同一筆資料（optimistic concurrency） | ★ | S | API#15, EF#25 | — | concurrency token / `rowversion`；`DbUpdateConcurrencyException`；API 回 409 Conflict |
| 15.15 | `SaveChanges` 修改五個 entity，第三個失敗，其他四個怎樣 | ★ | M | EF#26 | — | `SaveChanges` 預設包在一個 transaction 內，全部 rollback；跨多次 `SaveChanges` 才需要明確的 transaction |
| 15.16 | 在 production CI/CD 安全地套用 migration | ★ | M | API#14, EF#18 | — | 不要在 app 啟動時自動 migrate（多個 instance 會競爭）；產生 idempotent SQL script 或 migration bundle，在部署流程中審核並執行 |
| 15.17 | 「The model has changed since the last migration」；隊友手動改了 production schema，migrations 壞了 | ★ | S | EF#19, EF#20 | — | model 與 snapshot 不一致；schema drift：比對差異、建立 baseline migration，並禁止手動改 schema |
| 15.18 | 用 EF Core seed 參考資料 | ★ | M | EF#21 | — | `HasData`（隨 migration 一起套用）vs `UseSeeding` / `UseAsyncSeeding`（EF Core 9 起） |
| 15.19 | 實作 multi-tenancy 或 soft delete，但不想每個 query 都加 `Where` | ★ | S | EF#27 | — | global query filters；需要時用 `IgnoreQueryFilters()` |
| 15.20 | 把 value object 或 enum 存成自訂欄位型態 | ★ | M | EF#28 | — | value converters；owned types / complex types |
| 15.21 | 什麼時候在一個 app 中用多個 `DbContext` | ★ | S | EF#29 | — | bounded context、讀寫分離、不同的資料庫 |
| 15.22 | Fluent API vs data annotations，衝突時誰贏 | ★ | M | EF#30 | — | Fluent API 優先；Fluent API 讓 domain model 保持乾淨 |

## 16. Database at scale

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 16.1 | read replica 落後 4 秒，使用者存檔後馬上看到舊資料 | ★ | S | SR#22 | — | read-your-writes：寫入後短時間內讀 primary，或依 session 路由 |
| 16.2 | 夜間批次 job 鎖住 Orders table，API 開始回 500 | ★ | S | SR#23 | — | 分批處理、縮短 transaction、離峰執行；snapshot isolation（RCSI）減少讀寫互鎖 |
| 16.3 | 在 2 億筆的 table 加 NOT NULL 欄位且零停機 | ★ | S | SR#24 | — | expand / contract：先加 nullable 欄位 → 分批 backfill → 再加 NOT NULL constraint；新舊版本的程式要能共存 |
| 16.4 | 什麼時候離開 relational database，實際得到什麼 | ★ | S | SR#25 | — | 依存取模式選擇（document、key-value、time series）；代價是失去 join 與 transaction 保證 |

## 17. Architecture 與 design

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 17.1 | design patterns（含 thread-safe 的 Singleton 實作） | ★★ | — | CSC#28, ZTM#24 | ACHI, SDWH#13, SNS#151–155, SNS#158–161 | creational / structural / behavioral；Singleton 用 `Lazy<T>` 或 static initialization；在 DI 時代通常改用 Singleton lifetime |
| 17.2 | SOLID principles | ★ | — | GfG#64 | SNS#60, SNS#80–95, SNS#99 | 每個原則各舉一個 C# 的例子；B3 的重構題就是 SOLID 的實作練習 |
| 17.3 | 典型 .NET 應用程式的分層架構；Clean Architecture vs Vertical Slice Architecture | ★★ | M | GfG#65, API#31 | SDWH#1, SDWH#2 | presentation / business / data access；依技術分層 vs 依功能切片，Vertical Slice 減少跨層修改 |
| 17.4 | 用 EF Core 時還需要 Repository pattern 嗎 | ★ | S | API#29 | SNS#162–171 | `DbContext` 已是 unit of work，`DbSet` 已是 repository；generic repository 多半只多一層抽象；有意義的情況：封裝複雜 query、隔離 domain |
| 17.5 | CQRS 是什麼，何時是 overkill | ★ | M–S | API#30, HUB#15, MS#18 | — | 讀寫模型分離；簡單 CRUD 不需要；讀寫負載或模型差異大時才值得 |
| 17.6 | monolith vs microservices 的實際成本；何時**不該**用 microservices；反駁 CTO 拆分 monolith 的提議 | ★★ | J–S | ZTM#23, API#32, HUB#14, MS#1, MS#2 | — | 團隊規模、獨立部署需求、分散式系統的成本（網路、一致性、維運）；modular monolith 通常是更好的起點 |
| 17.7 | IoC 與 DI 是什麼、有何差異；service locator vs DI，哪個好；DI 一定要用 interface 嗎；DI 是 factory pattern 嗎 | — | — | — | SNS#96–98, SNS#174–183 | IoC 是原則（把控制權交給外部），DI 是實現 IoC 的一種方式；service locator 把依賴藏在程式內部、難以測試，一般視為 anti-pattern；DI 不一定要 interface，但 interface 讓替換與 mock 更容易；DI container 內部會用到 factory，但兩者目的不同（ASP.NET Core 的實作見 13.11） |
| 17.8 | composition vs aggregation vs association（含 UML 符號） | — | — | — | SNS#100–105 | association 是一般的關聯；aggregation 是 has-a，但兩者生命週期獨立（空心菱形）；composition 是強擁有，部分隨整體一起消滅（實心菱形）；composition over inheritance |
| 17.9 | factory patterns：simple factory vs factory method vs abstract factory；如何用 factory 移除 `if` 判斷 | — | — | — | SNS#172, SNS#173, SNS#184–191 | 集中建立物件以降低耦合；simple factory 是一個依參數回傳不同 type 的 method；factory method 交給 subclass 決定建立哪個 type；abstract factory 建立一系列相關的物件；用 `Dictionary<TKey, Func<T>>` 或 DI 註冊取代 `if` / `switch` |

## 18. Microservices 與分散式系統

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 18.1 | 如何決定一個 service 的邊界 | ★ | M | MS#3 | — | bounded context（DDD）、依業務能力切分、資料所有權；避免 distributed monolith |
| 18.2 | 不停止交付的前提下，把 monolith 遷移到 microservices | ★ | S | MS#4 | — | Strangler Fig：逐步拆出功能，用 gateway / proxy 導流 |
| 18.3 | service 之間能共用哪些 library（推測） | ★ | M | MS#5 | — | 共用 contract（DTO、message 定義）可以，共用 domain logic 是陷阱；shared library 要像 public API 一樣做版本管理 |
| 18.4 | service 之間如何溝通；REST、gRPC、messaging 怎麼選 | ★ | J–M | MS#6, MS#7 | — | 同步 vs 非同步；gRPC 適合內部高效能通訊；messaging 解耦且能吸收流量尖峰 |
| 18.5 | API Gateway 做什麼；mobile 每個畫面要打 5 個 API（BFF） | ★ | M–S | MS#8, MS#11 | — | routing、auth、rate limiting、aggregation（YARP、Ocelot）；Backend for Frontend 為每種 client 聚合資料 |
| 18.6 | service discovery：怎麼找到另一個 service 的位址 | ★ | M | MS#9 | — | DNS / Kubernetes Service；.NET Aspire 的 service discovery |
| 18.7 | 改了 event schema，production 的 consumer 壞了，應該怎麼做才對 | ★ | S | MS#10 | — | backward-compatible 的變更（只加欄位）、schema versioning、consumer-driven contract tests |
| 18.8 | 為何每個 service 要有自己的 database；為何不用 distributed transaction；Saga：orchestration vs choreography | ★ | M–S | MS#12, MS#13, MS#14 | — | 資料所有權與獨立部署；2PC 的可用性與耦合問題；Saga 用 compensating action；orchestration 集中控制，choreography 透過 event |
| 18.9 | order 存好了，`OrderPlaced` event 卻沒送出（Outbox pattern） | ★ | S | MS#15 | — | 在同一個 DB transaction 寫入資料與 outbox，再由背景程式發送 |
| 18.10 | 付款訊息被處理兩次、重複扣款；讓 payment endpoint 具備 idempotency | ★ | S | MS#16, HUB#13 | — | at-least-once delivery 一定會重送；idempotency key + 去重紀錄（inbox pattern） |
| 18.11 | 向 PM 解釋 eventual consistency | ★ | M | MS#17 | — | 資料最終會一致，但有時間差；用業務語言說明影響與補救方式 |
| 18.12 | circuit breaker 是什麼、在 .NET 怎麼加；retry 讓 outage 更嚴重，少了什麼 | ★ | M | MS#19, MS#20 | — | Polly / `Microsoft.Extensions.Http.Resilience`；exponential backoff + jitter、retry 上限、只 retry transient error，搭配 circuit breaker 避免 retry storm |
| 18.13 | 訊息一直失敗、無限重送（poison message） | ★ | S | MS#21 | — | 最大重試次數 + dead-letter queue |
| 18.14 | 一個慢的下游 service 拖垮整個結帳流程；哪些失敗不該讓使用者察覺 | ★ | M–S | MS#22, MS#23 | — | cascading failure：timeout、bulkhead、circuit breaker；graceful degradation（fallback、cache、改成非同步） |
| 18.15 | Service B 如何確認來自 Service A 的 request 合法，以及原始使用者是誰 | ★ | S | MS#28 | — | service identity（mTLS、client credentials）+ 傳遞使用者 token（token exchange / on-behalf-of） |
| 18.16 | .NET Aspire 解決什麼問題、不是什麼 | ★ | M | MS#30 | — | 本機開發的 orchestration、service discovery、OpenTelemetry 預設值、dashboard；不是 production 的部署平台，也不是 Kubernetes 的替代品 |
| 18.17 | background job processor 落後 200 萬則訊息 | ★ | S | HUB#12 | — | 先找瓶頸（consumer 處理速度、下游）；水平擴展 consumer、批次處理；backpressure 與優先順序 |

## 19. Testing

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 19.1 | 對連資料庫與外部服務的 API 做 integration test | ★ | M–S | API#33, HUB#17 | — | `WebApplicationFactory` + Testcontainers 跑真實的資料庫；外部服務用 stub（例如 WireMock） |
| 19.2 | unit test 與 integration test 各該測什麼 | ★ | M | API#34 | SDWH#5 | unit test：純邏輯；integration test：DI、middleware、EF Core 的實際行為 |
| 19.3 | 測試需要 authentication 的 endpoint | ★ | S | API#35 | — | 自訂 test authentication handler，注入假的 claims |
| 19.4 | dependency 升級後 production 壞了，但所有測試都通過，少了什麼 | ★ | S | SR#16 | — | 缺 integration / contract tests；測試環境和 production 不一致；鎖定版本、分階段 rollout |
| 19.5 | mocking 與 test doubles：mock vs stub vs fake；什麼不該 mock | — | — | 補充：[MS Learn](https://learn.microsoft.com/dotnet/core/testing/unit-testing-best-practices) | — | stub 回傳固定資料；mock 驗證互動是否發生；fake 是可運作的輕量實作（例如 in-memory）；Moq / NSubstitute；不要 mock 不屬於你的 type（先包一層）；不要 mock `DbContext`，改用真實資料庫（19.1）；測行為而不是實作細節；Arrange-Act-Assert |

## 20. Production 診斷與維運

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 20.1 | API 的 memory 整天上升、重啟才下降；process 佔 8 GB，但 heap snapshot 只有 2 GB | ★ | S | SR#1, SR#6 | — | `dotnet-counters` 看趨勢，`dotnet-gcdump` / `dotnet-dump` 比較 snapshot 找 GC root；其餘可能是 native memory、thread stacks、沒 dispose 的 unmanaged 資源 |
| 20.2 | production 很慢，不能 attach debugger 也不能部署 | ★ | S | SR#12 | — | `dotnet-counters`、`dotnet-trace`、`dotnet-dump`、`dotnet-stack`，加上現有的 metrics 與 traces |
| 20.3 | 一週發生一次、本機重現不了的 bug | ★ | S | SR#14 | — | 加強 telemetry 與 correlation；有條件的記錄；錯誤發生時自動收集 dump |
| 20.4 | p50 是 40ms、p99 是 6 秒，先看哪裡 | ★ | S | SR#17 | — | tail latency：GC pause、thread pool starvation、lock contention、慢的下游或特定資料 |
| 20.5 | dashboard 只能放四個數字；每個 service 該監控什麼；如何監控 production 的 API | ★ | M–S | SR#13, MS#27, API#39 | — | request rate、error rate、p99 latency、saturation（RED / USE）；latency 要看 percentile，不能看平均；OpenTelemetry |
| 20.6 | 實作 health checks；Kubernetes 一直重啟健康的 pod（liveness vs readiness） | ★ | J–M | API#37, MS#25 | — | liveness 只檢查 process 是否活著，不該檢查外部依賴；readiness 決定是否接流量 |
| 20.7 | structured logging；12 個 service 的 log；每天 40 GB 的 log 卻回答不了「這個 request 為何慢」 | ★ | M–S | API#36, MS#26, SR#15 | — | message template（Serilog / `ILogger`）、correlation id、log level 與 sampling；用 traces 回答「為什麼慢」，而不是靠更多 log |
| 20.8 | 一個 request 在六個 service 之間失敗，怎麼找出在哪裡 | ★ | M | MS#24 | — | distributed tracing（OpenTelemetry、W3C trace context） |
| 20.9 | 在 Kubernetes 上的 .NET API 如何 graceful shutdown | ★ | S | HUB#18 | — | SIGTERM → 停止接新 request、處理完進行中的 request；`HostOptions.ShutdownTimeout` 搭配 preStop / readiness |
| 20.10 | 如何 containerize .NET API；為何 container 是 microservices 的預設部署單位 | ★ | M | API#38, MS#29 | — | multi-stage Dockerfile 或 `dotnet publish /t:PublishContainer`；immutable、可攜、與 orchestrator 整合 |

## 21. Senior 判斷與技術現代化

| # | 題目 | 頻率 | 難度 | 來源 | 中文 | 考點 |
|---|---|---|---|---|---|---|
| 21.1 | 接手一個有三種互相競爭 pattern 的 codebase，第一個月做什麼 | ★ | S | SR#26 | — | 先理解再改；記錄現況與決策、選定方向並逐步收斂，不要一次重寫 |
| 21.2 | 團隊想採用新技術，你怎麼決定 | ★ | S | SR#27 | — | 要解決的問題、成本、團隊能力、退場方案；小範圍試點 |
| 21.3 | 有哪個技術決策你現在會做得不一樣（behavioral） | ★ | S | SR#28 | — | 誠實的反思 + 學到什麼；用 STAR 結構回答 |
| 21.4 | 哪些技術債該還、哪些可以留著 | ★ | S | SR#29 | — | 依「變更頻率 × 痛苦程度」排序，並和業務價值連結 |
| 21.5 | 繼承的架構是錯的，但不能重寫 | ★ | S | SR#30 | — | 逐步改善（strangler、anti-corruption layer），守住新程式碼的邊界 |
| 21.6 | 如何擴展到十倍的流量 | ★ | S | SR#31 | — | 先找瓶頸（通常是資料庫）；stateless 水平擴展、cache、改成非同步、讀寫分離 |
| 21.7 | .NET Framework 4.8 monolith 的現代化計畫；哪些東西在 .NET 10 沒有對應 | ★ | S | SR#32, SR#33 | — | 漸進式遷移（.NET Upgrade Assistant、先遷移 library、用 YARP 做 strangler）；沒有對應的：WCF server（社群的 CoreWCF）、Web Forms、AppDomain、.NET Remoting |
| 21.8 | 如何讓大型 codebase 跟上每年的 .NET 版本 | ★ | S | SR#34 | — | 跟隨 LTS、central package management、自動化升級與測試、每年排入升級時間 |
| 21.9 | .NET 10 在 Web API 開發上有什麼新東西 | ★ | S | API#43 | — | 依官方 release notes 準備 2–3 個重點（例如 Minimal API 內建 validation、cookie authentication 對 API 回 401、LINQ `LeftJoin`），並說明對專案的影響 |
| 21.10 | 團隊使用 AI coding 工具，如何避免品質下滑 | ★ | S | SR#35 | — | code review 標準不變、測試與 CI 把關、責任歸屬在提交的人 |

---

## 來源中過時或需要注意的內容

- **CSC#1**：說「最新版本是 C# 11」，已過時（.NET 10 已是 C# 14）。面試不會考版本號，但要知道近期版本的重點功能（record、pattern matching、primary constructors、collection expressions、`field` keyword）。
- **CSC#42**：介紹 binary / SOAP serialization。`BinaryFormatter` 有安全性問題，.NET 9 已移除其實作；現在的答案是 `System.Text.Json`。
- **CSC#40、CSC#47、GfG#32、GfG#33**：`ArrayList`、`Hashtable` 是 .NET 1.x 時代的 non-generic collection。面試問這題，重點是答出「為什麼要改用 `List<T>` / `Dictionary`」（type safety、boxing）。
- **CWM** 的答案大量引用 .NET 9 / 10 的新行為（13.8、13.19、13.22、6.10、6.12、9.5），是目前最新的；但若面試的公司還在用舊版 .NET，要能說明新舊版本的差異。

## 中文來源的品質

- **ACHI** 是 CSC 2020 年舊版的翻譯，CSC 的過時內容（binary serialization 等）也一併沿用；翻譯大致可讀，但有誤譯，例如標題「晚期繫結跟早期**細節**」（應為早期繫結）、「拋出例外跟**子句**」（原文是 `throw ex` vs `throw`）。
- **SNS** 是簡體中文機器翻譯成繁體，有不少中國用語（堆棧、線程、嵌套、創建）與明顯誤譯，看不懂題目時要對回英文：

| SNS 的題目 | 原意 |
|---|---|
| 最後需要什麼？（#26） | 為什麼需要 `finally`？ |
| 代表們需要什麼？（#28）、組播代表（#33） | 為什麼需要 delegate？、multicast delegate |
| 如何建立活動？（#35） | 如何建立 event？ |
| 什麼是最重要的？（#43） | 什麼是 overriding？ |
| 解釋幾代人？（#133） | 解釋 GC 的 generations？ |
| 創意設計模式（#153） | creational design patterns |

- **SDWH** 的題目很基礎，答案也短，但它涵蓋的 object initializers（3.14）、named / optional parameters（3.17）、operator overloading（SNS，4.10）正好對應 ROADMAP 裡原本看似價值偏低的 Exercism concept 題（`developer-privileges`、`wizards-and-warriors-2`、`hyperia-forex`）。

## 中文術語對照

台灣面試官用中文出題時，常見的術語（含 SNS 的中國用語）。聽到中文要能立刻對應到英文的觀念：

| 中文 | English |
|---|---|
| 託管 / 非託管程式碼 | managed / unmanaged code |
| 封箱、裝箱 / 拆箱 | boxing / unboxing |
| 數值型別、值型別 / 參考型別 | value type / reference type |
| 結構 / 類別 / 列舉 | struct / class / enum |
| 常數 / 唯讀 | `const` / `readonly` |
| 介面 / 抽象類別 | interface / abstract class |
| 屬性（注意：attribute 也常被譯成「屬性」或「特性」） | property |
| 擴充方法 | extension method |
| 委派、委託 / 多點傳送委派 | delegate / multicast delegate |
| 事件 | event |
| 密封類別 / 部分類別、分部類別 | sealed class / partial class |
| 巢狀類別、嵌套類 | nested class |
| 建構函式、建構子 / 建構函式鏈 / 靜態建構子 | constructor / constructor chaining / static constructor |
| 解構函式、析構函數 | destructor（finalizer） |
| 索引子 | indexer |
| 虛擬方法 | virtual method |
| 多載、重載 / 覆寫、覆蓋、重寫 | overloading / overriding（「重載」在台灣與中國的用法不一，聽到時要確認是哪一個） |
| 遮蔽、方法隱藏 | shadowing / method hiding（`new` modifier） |
| 多型、多態性 / 封裝 / 抽象化 / 繼承 | polymorphism / encapsulation / abstraction / inheritance |
| 早期繫結 / 晚期繫結 | early binding / late binding |
| 泛型 / 匿名型別 / 不規則陣列 / 雜湊表 | generics / anonymous type / jagged array / `Hashtable` |
| 存取修飾詞、存取修飾符 | access modifier |
| 反射 / 序列化 | reflection / serialization |
| 物件池 | object pooling |
| 多執行緒、線程 | multithreading / thread |
| 垃圾收集器、垃圾回收 / 世代 | garbage collector / generations |
| 弱引用 / 強引用 | weak reference / strong reference |
| 堆疊、堆棧 / 堆積、堆 | stack / heap |
| 強制轉換 / 隱含轉換 / 明確轉換 | casting / implicit conversion / explicit conversion |
| 中間語言 / 即時編譯器 / 公共語言執行時期 | IL / JIT / CLR |
| 通用型別系統 / 通用語言規範 | CTS / CLS |
| 依賴注入 / 控制反轉 / 依賴反轉、依賴倒置 | DI / IoC / dependency inversion |
| 組合 / 聚合 / 關聯 | composition / aggregation / association |
| 單例 / 工廠模式 / 抽象工廠 / 服務定位器 | singleton / factory pattern / abstract factory / service locator |
| 儲存庫模式 / 工作單元 | repository pattern / unit of work |

## 補充題（所有來源都沒有，2026-12-17 補上）

`refs/` 的來源整併完後，仍有一些面試常考的主題沒有被涵蓋，我依判斷補上 14 題，每題都附 Microsoft Learn 官方文件的連結作為依據（連結已確認有效）。頻率標「—」，因為它們不是來自題庫。

| 類別 | 補充的題目 | 補上的理由 |
|---|---|---|
| Type system | 2.12 `Equals` / `GetHashCode` 的契約、2.13 `decimal` vs `double` 與 integer overflow | 2.6、5.3 的追問一定會碰到；金額計算的 floating point 錯誤是實務上最常見的 bug 之一 |
| 語言 | 3.18 近期 C# 版本的重點功能 | 近期的面試指南普遍提到 primary constructors、collection expressions 等新功能 |
| Collections | 5.8 collection interface 的選擇、5.9 covariance / contravariance | API 設計與 generics 的進階追問 |
| Exception | 8.5 `Task.WhenAll` 與 `AggregateException` | async 與 exception 的交集，來源都只談其中一邊 |
| Concurrency | 10.13 `Channel<T>`、10.14 `TaskCompletionSource<T>` | 現代 .NET 的 producer / consumer 與 callback 轉 async 的標準做法 |
| String、date / time | 12.6 string interning、12.7 culture-sensitive 比較、12.8 `DateTime` vs `DateTimeOffset`、12.9 regex | 跨語系、時區、regex 是 production bug 的常見來源；也讓 ROADMAP A6 的 Exercism 題有了面試依據 |
| ASP.NET Core | 13.26 `HttpClient` 與 `IHttpClientFactory` | 經典陷阱（socket exhaustion），所有來源都沒提到 |
| Testing | 19.5 mocking 與 test doubles | 19.x 原本只談 integration test 與測試範圍 |

到這裡，原本列為缺口的主題都已補齊。之後若 CWM 的 C# Language、Async & Multithreading 專文發布，可以再對照一次。
