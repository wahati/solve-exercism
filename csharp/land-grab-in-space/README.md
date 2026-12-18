# Land Grab in Space

Welcome to Land Grab in Space on Exercism's C# Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Structs

C# `struct`s are closely related to `class`es. They have state and behavior. They have constructors that take arguments, instances can be assigned, tested for equality and stored in collections.

C# 的 `struct` 和 `class` 關係密切。它們都有 state 與 behavior, 有可接受參數的 constructor, instance 可以被指派、比較是否相等，也可以存放在 collection 中。

```csharp
enum Unit
{
    Kg,
    Lb
}
struct Weight
{
    private double count;
    private Unit unit;

    public Weight(double count, Unit unit)
    {
        this.count = count;
        this.unit = unit;
    }

    public override string ToString()
    {
        return count.ToString() + unit.ToString();
    }
}

new Weight(77.5, Unit.Kg).ToString();
// => "77.6Kg"
```

## Instructions

You have been tasked by the claims department of Isaacs Asteroid Exploration Co. to improve the performance of their land claim system.

Isaacs Asteroid Exploration Co. 的 claims 部門委託你改善他們土地申請系統的效能。

Every time a new asteroid is ready for exploitation speculators are invited to stake their claim to a plot of land. The asteroid's land is divided into 4 sided plots. Speculators claim the land by specifying its dimensions.

每當有新的小行星可供開採時，投機者會受邀申請一塊土地。小行星的土地被劃分成四邊形的 plot, 投機者透過指定土地的尺寸來申請。

Your goal is to develop a performant system to handle the land rush that has in the past caused the website to crash.

你的目標是開發一個高效能的系統，來應付過去曾讓網站當機的搶地潮。

The unit of measure is 100 meters but can be ignored in these tasks.

度量單位是 100 公尺，但在這些任務中可以忽略。

## 1. Define a Plot

Complete the implementation of the `Plot` struct which comprises 4 coord structs (which it accepts in its constructor).

完成 `Plot` struct 的實作，它由 4 個 coord struct 組成(透過 constructor 傳入)。

## 2. Speculators can stake their claim by specifying a plot identified by its dimensions

Implement the `ClaimsHandler.StakeClaim()` method to allow a claim to be registered.

實作 `ClaimsHandler.StakeClaim()` method, 讓申請可以被登記。

Implement the `ClaimsHandler.IsClaimStaked()` method to determine whether a claim has been staked.

實作 `ClaimsHandler.IsClaimStaked()` method, 判斷某塊地是否已被申請。

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.IsClaimStaked(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
// => true
```

## 3. Check whether the current claim is the same as the last one.

Implement the `ClaimsHandler.IsLastClaim()` method to compare the current claim with the previous one.

實作 `ClaimsHandler.IsLastClaim()` method, 比較目前的申請與上一筆申請是否相同。

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.IsLastClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
// => true
```

## 4. Find the plot claimed that has the longest side for research purposes

Implement the `ClaimsHandler.GetClaimWithLongestSide()` method to examine all registered claims and return the plot with the longest side. The coordinate data in a plot is guaranteed to be in a contiguous rectangular shape.

實作 `ClaimsHandler.GetClaimWithLongestSide()` method, 檢查所有已登記的申請，回傳擁有最長邊的 plot。保證每個 plot 的座標資料構成連續的矩形。

```csharp
var ch = new ClaimsHandler();
ch.StakeClaim(new Plot(new Coord(1,1), new Coord(2,1), new Coord(1,2), new Coord(2,2)));
ch.StakeClaim(new Plot(new Coord(10,1), new Coord(20,1), new Coord(10,2), new Coord(20,2)));
ch.GetClaimWithLongestSide();
// => new Plot(new Coord(1,1), new Coord(20,1), new Coord(1,2), new Coord(2,2))
```

## Source

### Created by

- @mikedamay

### Contributed to by

- @efx
- @jrr
- @ErikSchierboom
- @yzAlvin
