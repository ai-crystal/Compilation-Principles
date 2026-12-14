# 解释器、虚拟机与即时编译

> 边跑边译

不是所有程序都要提前编译。很多语言选择先翻译成字节码，运行时再解释或即时编译，这条路撑起了 Java、JavaScript、Python、Lua 和 WebAssembly。这一册讲解释器如何工作，字节码如何设计，垃圾回收如何与编译器配合，JIT 又如何判断哪些代码值得优化、什么时候退回解释执行。

读完之后，你对“为什么这个程序启动慢”“为什么预热之后变快”“为什么同样的代码在两种运行时上性能差一倍”这类问题，会有具体的答案。

共 9 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="../../output/v6-runtime.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　先让程序跑起来

- [第 1 章　不用编译也能跑](chapters/ch01.md)
- [第 2 章　字节码设计](chapters/ch02.md)
- [第 3 章　虚拟机运行时](chapters/ch03.md)

### 第二编　把热的部分变快

- [第 4 章　垃圾回收](chapters/ch04.md)
- [第 5 章　解释器的速度](chapters/ch05.md)
- [第 6 章　即时编译基础](chapters/ch06.md)

### 第三编　在约束里做选择

- [第 7 章　优化型 JIT](chapters/ch07.md)
- [第 8 章　现代运行时](chapters/ch08.md)
- [第 9 章　取舍与前沿](chapters/ch09.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
