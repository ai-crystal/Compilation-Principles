# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的主要术语
:::

| 中文 | 英文 | 一句话解释 |
| --- | --- | --- |
| 编译器 | compiler | 把源程序翻译成目标代码的程序 |
| 解释器 | interpreter | 直接读取并执行源程序的程序 |
| 词法分析 | lexical analysis | 把字符流切分成记号的阶段 |
| 记号 | token | 词法分析输出的最小语法单位 |
| 词素 | lexeme | 记号对应的原始字符串 |
| 语法分析 | syntax analysis, parsing | 把记号组织成语法树的阶段 |
| 语法树 | syntax tree | 表示程序语法结构的树 |
| 抽象语法树 | abstract syntax tree, AST | 去掉冗余细节、只保留结构的语法树 |
| 语义分析 | semantic analysis | 检查名字、类型等上下文相关的规则 |
| 符号表 | symbol table | 记录名字、类型与位置的表 |
| 作用域 | scope | 名字可见的代码范围 |
| 上下文无关文法 | context-free grammar | 用产生式描述语法结构的文法 |
| 产生式 | production | 文法中一条“左边可展开为右边”的规则 |
| 二义性 | ambiguity | 同一串输入存在多棵语法树 |
| 递归下降 | recursive descent | 为每个非终结符写一个函数的分析方法 |
| 预测分析 | predictive parsing | 只看前瞻记号就能决定规则的 LL 分析 |
| 移进归约 | shift-reduce | 自底向上分析的基本动作 |
| 中间表示 | intermediate representation, IR | 介于源语言与目标机器之间的程序形式 |
| 三地址码 | three-address code | 每条指令最多三个操作数的 IR |
| 控制流图 | control flow graph, CFG | 以基本块为节点的有向图 |
| 基本块 | basic block | 只有单入口单出口的一段直线代码 |
| 静态单赋值 | static single assignment, SSA | 每个变量只赋值一次的 IR 形式 |
| φ 函数 | phi function | SSA 中在汇合点选择来源的记号 |
| 数据流分析 | data flow analysis | 在 CFG 上迭代求解的静态分析框架 |
| 常量传播 | constant propagation | 把已知常量代入使用处的优化 |
| 公共子表达式消除 | common subexpression elimination | 复用重复计算结果的优化 |
| 死代码消除 | dead code elimination | 删除结果无用的代码 |
| 内联 | inlining | 把被调用函数体展开到调用点的优化 |
| 循环不变量外提 | loop-invariant code motion | 把循环内不变的计算搬到循环外 |
| 向量化 | vectorization | 把标量运算合并成 SIMD 指令 |
| 寄存器分配 | register allocation | 决定每个值放在哪个寄存器或栈位置 |
| 图着色 | graph coloring | 用干扰图着色的方式分配寄存器 |
| 指令选择 | instruction selection | 把 IR 操作映射成目标指令 |
| 指令调度 | instruction scheduling | 重排指令以减少流水线停顿 |
| 调用约定 | calling convention | 参数传递、寄存器保存等调用规则 |
| 应用二进制接口 | application binary interface, ABI | 二进制层面的调用与布局约定 |
| 链接器 | linker | 合并目标文件、解析符号并生成可执行文件 |
| 重定位 | relocation | 链接时填写地址的过程 |
| 动态链接 | dynamic linking | 运行时加载并解析共享库 |
| 即时编译 | just-in-time compilation, JIT | 运行时把字节码编译成机器码 |
| 去优化 | deoptimization | 投机优化失败后退回未优化状态 |
| 垃圾回收 | garbage collection, GC | 自动回收不再使用的对象 |
| 编译期优化 | compile-time optimization | 在生成代码前完成的程序改写 |
| 未定义行为 | undefined behavior | 语言标准未规定结果的行为 |
