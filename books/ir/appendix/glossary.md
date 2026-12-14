# 附录　术语中英对照

表里收录本书用到的主要术语。中文名取常见译法，英文原文按字母顺序大致分组，读论文和源码时按英文找更省事。有些词在中文里有几种叫法，这里选最不容易混淆的那个。

::: {.tabcap}
表 A-1　术语中英对照
:::

| 中文 | 英文 | 一句话说明 |
| --- | --- | --- |
| 中间表示 | intermediate representation | 前后端之间那层与机器无关的代码形式 |
| 三地址码 | three-address code | 每条指令最多一个运算符、三个地址 |
| 静态单赋值 | static single assignment | 每个变量只赋值一次的形式 |
| φ 函数 | phi function | 合流点上按入边选值的假想函数 |
| 方言 | dialect | 多级中间表示里一套自定义的操作与类型 |
| 基本块 | basic block | 只有一个入口一个出口的连续指令段 |
| 控制流图 | control-flow graph | 以基本块为节点、跳转为边的图 |
| 支配 | dominance | 从入口到某点的所有路径都经过某块 |
| 支配边界 | dominance frontier | 支配作用刚好失效的位置集合 |
| 自然循环 | natural loop | 由回边和循环头圈出的单入口循环 |
| 回边 | back edge | 指向支配自己那个块的边 |
| 循环头 | loop header | 循环的唯一入口块 |
| 前导块 | preheader | 插在循环头之前、循环之外的空块 |
| 数据流分析 | data-flow analysis | 沿控制流传播程序性质直到不动点 |
| 到达定值 | reaching definitions | 哪些赋值可能产生当前值 |
| 活跃变量 | liveness | 变量的当前值将来是否还会被读到 |
| 可用表达式 | available expressions | 所有路径上都算过且操作数未变的表达式 |
| 格 | lattice | 带偏序和上下确界的抽象值集合 |
| 不动点 | fixed point | 再迭代一次也不变的解 |
| 抽象解释 | abstract interpretation | 用抽象域近似具体语义的框架 |
| 常量折叠 | constant folding | 编译期算出常量表达式的结果 |
| 公共子表达式消除 | common subexpression elimination | 重复的表达式只算一次 |
| 全局值编号 | global value numbering | 给等价的值编同一个号 |
| 死代码消除 | dead code elimination | 删掉结果没人用且无副作用的代码 |
| 内联 | inlining | 把被调函数的函数体复制到调用点 |
| 相位顺序问题 | phase ordering problem | pass 顺序不同导致效果不同的现象 |
| 强度削弱 | strength reduction | 用加法等便宜运算替代乘法等昂贵运算 |
| 循环不变量外提 | loop-invariant code motion | 把每轮结果相同的计算搬到循环外 |
| 循环展开 | loop unrolling | 复制循环体以减少控制开销 |
| 向量化 | vectorization | 把多条标量运算打包成向量指令 |
| 循环携带依赖 | loop-carried dependence | 不同轮次之间的数据依赖 |
| 多面体模型 | polyhedral model | 用整数格点和线性约束描述循环变换 |
| 别名 | alias | 两个表达式指向同一块内存 |
| 指向集 | points-to set | 一个指针可能指向的对象集合 |
| 逃逸分析 | escape analysis | 判断对象的地址是否流出本函数 |
| 标量替换 | scalar replacement | 把不逃逸的对象拆成若干标量 |
| 内存 SSA | memory SSA | 给每次访存建立版本的分析形式 |
| 翻译验证 | translation validation | 每次编译后检查输出与输入语义一致 |
| 未定义行为 | undefined behavior | 语言规范不作要求的程序行为 |
| pass 管线 | pass pipeline | 按顺序组织的一串分析与变换 |
