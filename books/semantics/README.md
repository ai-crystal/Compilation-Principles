# 语义分析与类型系统

> 让程序讲得通

编译器读懂语法之后，还要回答更深的问题：这个名字指的是哪个变量，这个表达式是什么类型，这次赋值会不会把整数塞进字符串里。这一册讲语义分析与类型系统，从符号表和作用域开始，一直讲到泛型、类型推导与子类型。

重点不在背类型规则，而在理解规则为什么这么定，以及它怎样影响语言设计。读完你会明白为什么有些语言要求写类型标注，为什么有的类型错误拖到运行时才报，为什么泛型在 C++ 和 Java 里的实现差得那么远。

共 9 章

[从第 1 章开始](chapters/ch01.md)　·　<a href="../../output/v3-semantics.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

### 第一编　名字指向哪里

- [第 1 章　语义从哪里开始](chapters/ch01.md)
- [第 2 章　符号表与作用域](chapters/ch02.md)
- [第 3 章　名字解析](chapters/ch03.md)

### 第二编　类型说明了什么

- [第 4 章　类型与类型规则](chapters/ch04.md)
- [第 5 章　泛型与多态](chapters/ch05.md)
- [第 6 章　类型推导](chapters/ch06.md)

### 第三编　落到中间表示

- [第 7 章　子类型、变型与空值](chapters/ch07.md)
- [第 8 章　高级类型特性](chapters/ch08.md)
- [第 9 章　语义分析落地](chapters/ch09.md)

### 附录

- [术语中英对照](appendix/glossary.md)

---

[返回系列首页](../../README.md)
