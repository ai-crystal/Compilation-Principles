# 词法与语法分析

> 把文本读成结构

词法与语法分析是编译器的入口，也是形式语言理论最落地的地方。这一册从一段文本如何被切成记号讲起，把正则表达式、有限自动机、上下文无关文法、LL 与 LR 分析一条线走通，再讲到 yacc、ANTLR 这些工具内部到底做了什么。

除了原理，也写工程上的取舍：手写扫描器为什么常常比生成的更快，冲突该怎么调，错误消息为什么难写，IDE 里那份永远不结束的增量解析又是怎么回事。

共 9 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="../../output/v2-parsing.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　把文本切开

- [第 1 章　先把文本切成记号](chapters/ch01.md)
- [第 2 章　正则表达式与有限自动机](chapters/ch02.md)
- [第 3 章　手写一个词法分析器](chapters/ch03.md)

### 第二编　把记号组织起来

- [第 4 章　文法与推导](chapters/ch04.md)
- [第 5 章　自顶向下分析](chapters/ch05.md)
- [第 6 章　自底向上分析](chapters/ch06.md)

### 第三编　工具与工程

- [第 7 章　用工具生成分析器](chapters/ch07.md)
- [第 8 章　更强的分析技术](chapters/ch08.md)
- [第 9 章　现代解析器工程](chapters/ch09.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
