# Lucian's Luscious Lasagna

Welcome to Lucian's Luscious Lasagna on Exercism's C# Track.
If you need help running the tests or submitting your code, check out `HELP.md`.
If you get stuck on the exercise, check out `HINTS.md`, but try and solve it without using those first :)

## Introduction

## Basics

C# is a statically-typed language, which means that everything has a type at compile-time. Assigning a value to a name is referred to as defining a variable. A variable can be defined either by explicitly specifying its type, or by letting the C# compiler infer its type based on the assigned value (known as _type inference_). Therefore, the following two variable definitions are equivalent:

C# 是 statically-typed 語言, 也就是所有東西在 compile-time 都有型別。把值指定給一個名稱稱為定義變數。定義變數時可以明確指定型別, 也可以讓 C# compiler 依據指定的值推斷型別 (稱為 _type inference_)。因此, 下面兩個變數定義是等價的:

```csharp
int explicitVar = 10; // Explicitly typed
var implicitVar = 10; // Implicitly typed
```

Updating a variable's value is done through the `=` operator. Once defined, a variable's type can never change.

更新變數的值要用 `=` operator。變數一旦定義, 它的型別就永遠不能改變。

```csharp
var count = 1; // Assign initial value
count = 2;     // Update to new value

// Compiler error when assigning different type
// count = false;
```

C# is an [object-oriented language][object-oriented-programming] and requires all functions to be defined in a _class_. The `class` keyword is used to define a class. Objects (or _instances_) are created by using the `new` keyword.

C# 是 [object-oriented language][object-oriented-programming], 所有 function 都必須定義在 _class_ 裡。定義 class 要用 `class` keyword。物件 (或稱 _instances_) 則用 `new` keyword 建立。

```csharp
class Calculator
{
    // ...
}

var calculator = new Calculator();
```

A function within a class is referred to as a _method_. Each method can have zero or more parameters. All parameters must be explicitly typed, there is no type inference for parameters. Similarly, the return type must also be made explicit. Values are returned from methods using the `return` keyword. To allow a method to be called by code in other files, the `public` access modifier must be added.

class 裡的 function 稱為 _method_。每個 method 可以有零個或多個 parameter。所有 parameter 都必須明確指定型別, parameter 沒有 type inference。同樣地, 回傳型別也必須明確寫出。method 用 `return` keyword 回傳值。要讓其他檔案的程式碼能呼叫某個 method, 必須加上 `public` access modifier。

```csharp
class Calculator
{
    public int Add(int x, int y)
    {
        return x + y;
    }
}
```

Methods are invoked using dot (`.`) syntax on an instance, specifying the method name to call and passing arguments for each of the method's parameters. Arguments can optionally specify the corresponding parameter's name.

呼叫 method 時, 在 instance 上用點 (`.`) 語法, 指定要呼叫的 method 名稱, 並為 method 的每個 parameter 傳入 argument。argument 可以選擇性地指定對應的 parameter 名稱。

```csharp
var calculator = new Calculator();
var sum_v1 = calculator.Add(1, 2);
var sum_v2 = calculator.Add(x: 1, y: 2);
```

Scope in C# is defined between the `{` and `}` characters.

C# 的 scope 由 `{` 和 `}` 字元之間的範圍界定。

C# supports two types of comments. Single line comments are preceded by `//` and multiline comments are inserted between `/*` and `*/`.

C# 支援兩種註解。單行註解以 `//` 開頭, 多行註解則寫在 `/*` 和 `*/` 之間。

[object-oriented-programming]: https://docs.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/object-oriented-programming

## Instructions

Lucian's girlfriend is on her way home and he hasn't cooked their anniversary dinner!

Lucian 的女朋友正在回家的路上, 而他還沒煮好他們的週年紀念晚餐!

In this exercise, you're going to write some code to help Lucian cook an exquisite lasagna from his favorite cook book.

在這個練習中, 你要寫一些程式碼, 幫 Lucian 照著他最愛的食譜煮出一道精緻的千層麵。

You have four tasks, all related to the time spent cooking the lasagna.

你有四個任務, 全都和煮千層麵花費的時間有關。

## 1. Define the expected oven time in minutes

Define the `Lasagna.ExpectedMinutesInOven()` method that does not take any parameters and returns how many minutes the lasagna should be in the oven. According to the cooking book, the expected oven time in minutes is 40:

定義 `Lasagna.ExpectedMinutesInOven()` method, 它不接受任何 parameter, 回傳千層麵應該在烤箱裡烤幾分鐘。根據食譜, 預期的烘烤時間是 40 分鐘:

```csharp
var lasagna = new Lasagna();
lasagna.ExpectedMinutesInOven();
// => 40
```

## 2. Calculate the remaining oven time in minutes

Define the `Lasagna.RemainingMinutesInOven()` method that takes the actual minutes the lasagna has been in the oven as a parameter and returns how many minutes the lasagna still has to remain in the oven, based on the expected oven time in minutes from the previous task.

定義 `Lasagna.RemainingMinutesInOven()` method, 它接受千層麵實際已經在烤箱裡的分鐘數作為 parameter, 並依據上一個任務的預期烘烤時間, 回傳千層麵還要在烤箱裡烤幾分鐘。

```csharp
var lasagna = new Lasagna();
lasagna.RemainingMinutesInOven(30);
// => 10
```

## 3. Calculate the preparation time in minutes

Define the `Lasagna.PreparationTimeInMinutes()` method that takes the number of layers you added to the lasagna as a parameter and returns how many minutes you spent preparing the lasagna, assuming each layer takes you 2 minutes to prepare.

定義 `Lasagna.PreparationTimeInMinutes()` method, 它接受你為千層麵加了幾層作為 parameter, 回傳你花了幾分鐘準備千層麵, 假設每一層要花 2 分鐘準備。

```csharp
var lasagna = new Lasagna();
lasagna.PreparationTimeInMinutes(2);
// => 4
```

## 4. Calculate the elapsed time in minutes

Define the `Lasagna.ElapsedTimeInMinutes()` method that takes two parameters: the first parameter is the number of layers you added to the lasagna, and the second parameter is the number of minutes the lasagna has been in the oven. The function should return how many minutes you've worked on cooking the lasagna, which is the sum of the preparation time in minutes, and the time in minutes the lasagna has spent in the oven at the moment.

定義 `Lasagna.ElapsedTimeInMinutes()` method, 它接受兩個 parameter: 第一個是你為千層麵加了幾層, 第二個是千層麵已經在烤箱裡烤了幾分鐘。這個 function 要回傳你到目前為止花在煮千層麵上的分鐘數, 也就是準備時間加上千層麵目前已經在烤箱裡的時間。

```csharp
var lasagna = new Lasagna();
lasagna.ElapsedTimeInMinutes(3, 20);
// => 26
```

## Source

### Created by

- @ErikSchierboom

### Contributed to by

- @yzAlvin