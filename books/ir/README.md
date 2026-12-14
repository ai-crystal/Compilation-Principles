# 中间表示与优化

> 把代码越改越快

中间表示是编译器的中枢。前端把各种语言翻译成它，后端从它生成各种机器码，优化则在它身上反复打磨。这一册讲三地址码、控制流图、数据流分析和 SSA，讲常量传播、内联、循环优化这些常见变换到底在改什么。

同时强调一件容易被忽略的事：优化必须保持语义不变。所以还要谈别名分析、编译器自身的 bug、翻译验证，以及 LLVM 与 MLIR 这套现代基础设施如何组织成千上万个 pass。

共 9 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="../../output/v4-ir.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　把程序摊平

- [第 1 章　为什么要中间表示](chapters/ch01.md)
- [第 2 章　常见 IR 形态](chapters/ch02.md)
- [第 3 章　控制流图与支配关系](chapters/ch03.md)

### 第二编　在图上做变换

- [第 4 章　数据流分析](chapters/ch04.md)
- [第 5 章　SSA](chapters/ch05.md)
- [第 6 章　局部与全局优化](chapters/ch06.md)

### 第三编　循环、内存与正确性

- [第 7 章　循环优化](chapters/ch07.md)
- [第 8 章　别名与内存优化](chapters/ch08.md)
- [第 9 章　正确性与基础设施](chapters/ch09.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
