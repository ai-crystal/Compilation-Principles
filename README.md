# 编译原理

> 六册书，从一行代码到机器指令

这套书讲的是“程序怎样被翻译”：你写的文字如何被切开、读成结构、检查出毛病、改写成更快的形状，最后变成处理器能执行的指令。六册里，第一册是入门，把整条流水线走一遍，顺带讲清楚六十年来编译器是怎样一步步变成今天这个样子的；后面五册各自深入一段，词法与语法分析、语义分析与类型系统、中间表示与优化、代码生成与后端、解释器与即时编译。

入门册尽量浅，但重要环节一个不落。专题册彼此独立，按兴趣挑着读即可，不必按顺序。书里没有习题，也不要求背定义。

作者：Dr. Dezeming　·　2026

**在线阅读**：[在线阅读站](https://ai-crystal.github.io/Compilation-Principles/)　·　**仓库**：[GitHub 仓库](https://github.com/ai-crystal/Compilation-Principles)

## 分册

| 册 | 书名 | 一句话 | 在线阅读 | PDF |
| --- | --- | --- | --- | --- |
| 01 | [编译原理入门](books/basic/README.md) | 一条完整的翻译流水线，从历史讲到 JIT | [阅读](books/basic/README.md) | <a href="output/v1-basics.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 02 | [词法与语法分析](books/parsing/README.md) | 一串字符怎样变成一棵语法树 | [阅读](books/parsing/README.md) | <a href="output/v2-parsing.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 03 | [语义分析与类型系统](books/semantics/README.md) | 名字指向哪里，类型说明了什么 | [阅读](books/semantics/README.md) | <a href="output/v3-semantics.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 04 | [中间表示与优化](books/ir/README.md) | 编译器在中间地带做的那些手术 | [阅读](books/ir/README.md) | <a href="output/v4-ir.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 05 | [代码生成与后端](books/codegen/README.md) | 寄存器不够用时编译器怎么办 | [阅读](books/codegen/README.md) | <a href="output/v5-codegen.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 06 | [解释器、虚拟机与即时编译](books/runtime/README.md) | 不生成可执行文件，程序也能跑得很快 | [阅读](books/runtime/README.md) | <a href="output/v6-runtime.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |

## 怎么读

- 完全没接触过编译器：从第一册读起，按顺序读完，对整条流水线有印象之后再看专题。
- 只想弄明白报错和语法：第一册前七章，接第二册。
- 在写解释器、脚本语言或者配置语言：第二、三册，然后直接读第六册。
- 关心性能，想知道 -O2 到底做了什么：第一册第八章，然后第四、五册。
- 做语言或工具链的工程实现：第三册讲语义与前端落地，第五册讲后端与链接，两本配合着看。

## 许可

本系列文字与插图采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可发布，转载请注明作者与出处。书中引用的论文、标准与产品资料归各自作者所有。

---

作者：Dr. Dezeming　·　2026
