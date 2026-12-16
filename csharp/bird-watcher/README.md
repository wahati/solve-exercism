# Bird Watcher

Welcome to Bird Watcher on Exercism's C# Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Arrays

In C#, data structures that can hold zero or more elements are known as _collections_. An **array** is a collection that has a fixed size/length and whose elements must all be of the same type. Elements can be assigned to an array or retrieved from it using an index. C# arrays are zero-based, meaning that the first element's index is always zero:

在 C# 中, 可以容納零個或多個元素的資料結構稱為 _collections_。**array** 是一種大小 / 長度固定、且所有元素都必須是同一型別的 collection。可以透過 index 把元素指定給 array, 或從 array 取出元素。C# 的 array 是 zero-based, 也就是第一個元素的 index 永遠是零:

```csharp
// Declare array with explicit size (size is 2)
int[] twoInts = new int[2];

// Assign second element by index
twoInts[1] = 8;

// Retrieve the second element by index
twoInts[1] == 8; // => true
```

Arrays can also be defined using a shortcut notation that allows you to both create the array and set its value. As the compiler can now tell how many elements the array will have, the length can be omitted:

array 也可以用簡寫語法定義, 同時建立 array 並設定它的值。因為 compiler 這時能知道 array 會有幾個元素, 所以可以省略長度:

```csharp
// Three equivalent ways to declare and initialize an array (size is 3)
int[] threeIntsV1 = new int[] { 4, 9, 7 };
int[] threeIntsV2 = new[] { 4, 9, 7 };
int[] threeIntsV3 = { 4, 9, 7 };
```

Arrays can be manipulated by either calling an array instance's methods or properties, or by using the static methods defined in the `Array` class.

操作 array 的方式有兩種: 呼叫 array instance 的 method 或 property, 或使用 `Array` class 定義的 static method。

## For Loops

A `for` loop allows one to repeatedly execute code in a loop until a condition is met.

`for` loop 會重複執行迴圈裡的程式碼, 直到滿足某個條件為止。

```csharp
for (int i = 0; i < 5; i++)
{
    System.Console.Write(i);
}

// => 01234
```

A `for` loop consists of four parts:

`for` loop 由四個部分組成:

1. The initializer: executed once before entering the loop. Usually used to define variables used within the loop.
   - initializer: 進入迴圈前執行一次。通常用來定義迴圈中會用到的變數。
2. The condition: executed before each loop iteration. The loop continues to execute while this evaluates to `true`.
   - condition: 每次迴圈迭代前執行。只要它的結果是 `true`, 迴圈就會繼續執行。
3. The iterator: execute after each loop iteration. Usually used to modify (often: increment/decrement) the loop variable(s).
   - iterator: 每次迴圈迭代後執行。通常用來修改迴圈變數 (常見的是 increment / decrement)。
4. The body: the code that gets executed each loop iteration.
   - body: 每次迴圈迭代時執行的程式碼。

## Foreach Loops

The fact that an array is also a _collection_ means that, besides accessing values by index, you can iterate over _all_ its values using a `foreach` loop:

array 同時也是一種 _collection_, 這代表除了用 index 存取值之外, 你也可以用 `foreach` loop 迭代它的 _所有_ 值:

```csharp
char[] vowels = new [] { 'a', 'e', 'i', 'o', 'u' };

foreach (char vowel in vowels)
{
    // Output the vowel
    System.Console.Write(vowel);
}

// => aeiou
```

## Instructions

You're an avid bird watcher that keeps track of how many birds have visited your garden in the last seven days.

你是一位熱衷的賞鳥人, 會記錄過去七天有多少隻鳥造訪你的花園。

You have six tasks, all dealing with the numbers of birds that visited your garden.

你有六個任務, 全都和造訪你花園的鳥的數量有關。

## 1. Check what the counts were last week

For comparison purposes, you always keep a copy of last week's counts nearby, which were: 0, 2, 5, 3, 7, 8 and 4. Implement the (_static_) `BirdCount.LastWeek()` method that returns last week's counts:

為了方便比較, 你總是把上週的數量記錄放在手邊, 分別是: 0, 2, 5, 3, 7, 8 和 4。實作 (_static_) `BirdCount.LastWeek()` method, 回傳上週的數量:

```csharp
BirdCount.LastWeek();
// => [0, 2, 5, 3, 7, 8, 4]
```

## 2. Check how many birds visited today

Implement the `BirdCount.Today()` method to return how many birds visited your garden today. The bird counts are ordered by day, with the first element being the count of the oldest day, and the last element being today's count.

實作 `BirdCount.Today()` method, 回傳今天有多少隻鳥造訪你的花園。鳥的數量依日期排序, 第一個元素是最早那一天的數量, 最後一個元素是今天的數量。

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.Today();
// => 1
```

## 3. Increment today's count

Implement the `BirdCount.IncrementTodaysCount()` method to increment today's count:

實作 `BirdCount.IncrementTodaysCount()` method, 把今天的數量加一:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.IncrementTodaysCount();
birdCount.Today();
// => 2
```

## 4. Check if there was a day with no visiting birds

Implement the `BirdCount.HasDayWithoutBirds()` method that returns `true` if there was a day at which zero birds visited the garden; otherwise, return `false`:

實作 `BirdCount.HasDayWithoutBirds()` method: 如果有某一天沒有任何鳥造訪花園, 就回傳 `true`; 否則回傳 `false`:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.HasDayWithoutBirds();
// => true
```

## 5. Calculate the number of visiting birds for the first number of days

Implement the `BirdCount.CountForFirstDays()` method that returns the number of birds that have visited your garden from the start of the week, but limit the count to the specified number of days from the start of the week.

實作 `BirdCount.CountForFirstDays()` method, 回傳從這週開始算起造訪你花園的鳥的數量, 但只計算從這週第一天起的指定天數。

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.CountForFirstDays(4);
// => 14
```

## 6. Calculate the number of busy days

Some days are busier than others. A busy day is one where five or more birds have visited your garden.
Implement the `BirdCount.BusyDays()` method to return the number of busy days:

有些日子比其他日子忙碌。忙碌的一天是指有五隻以上的鳥造訪你花園的日子。
實作 `BirdCount.BusyDays()` method, 回傳忙碌的天數:

```csharp
int[] birdsPerDay = { 2, 5, 0, 7, 4, 1 };
var birdCount = new BirdCount(birdsPerDay);
birdCount.BusyDays();
// => 2
```

## Source

### Created by

- @ErikSchierboom

### Contributed to by

- @yzAlvin