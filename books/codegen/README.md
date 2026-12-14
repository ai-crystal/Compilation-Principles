# 代码生成与后端

> 落到真实机器上

前端决定程序能不能被读懂，后端决定它跑得多快。这一册从中间表示出发，讲指令选择、寄存器分配、指令调度、调用约定，一直讲到目标文件、链接器和加载器，也就是一段代码怎样变成硬盘上那个能双击运行的文件。

书里用 x86、ARM、RISC-V 做对照，说明不同机器为什么催生不同的后端策略；也谈 SIMD、GPU 和内存模型给后端带来的新约束。最后回到工程：调试信息、性能回归、跨平台适配，这些活儿占掉后端工程师大部分时间。

共 9 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="../../output/v5-codegen.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　从 IR 到指令

- [第 1 章　后端要做什么](chapters/ch01.md)
- [第 2 章　目标机器与指令集](chapters/ch02.md)
- [第 3 章　指令选择](chapters/ch03.md)

### 第二编　资源与约定

- [第 4 章　寄存器分配](chapters/ch04.md)
- [第 5 章　指令调度与流水线](chapters/ch05.md)
- [第 6 章　调用约定与栈帧](chapters/ch06.md)

### 第三编　真实世界

- [第 7 章　目标文件、链接与加载](chapters/ch07.md)
- [第 8 章　面向现代硬件的后端](chapters/ch08.md)
- [第 9 章　后端的工程现实](chapters/ch09.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
