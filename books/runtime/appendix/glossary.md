# 附录　术语中英对照

表里的英文是书里用到的主要形式，个别术语在文献中有多种叫法，括号内给出常见的另一种。释义只求把人拽回上下文，不求完整定义。

::: {.tabcap}
表 A-1　术语中英对照
:::

| 中文 | 英文 | 释义 |
| --- | --- | --- |
| 抽象语法树 | abstract syntax tree | 语法分析的输出，用树表示程序结构 |
| 解释器 | interpreter | 在运行期直接执行源程序或其中间形式的程序 |
| 树遍历解释器 | tree-walking interpreter | 在语法树上递归求值的解释器 |
| 字节码 | bytecode | 面向虚拟机的紧凑指令序列 |
| 虚拟机 | virtual machine | 执行字节码并提供运行环境的软件 |
| 常量池 | constant pool | 集中存放字面量与符号引用的表，指令只写下标 |
| 字节码校验 | bytecode verification | 加载时证明字节码类型安全的数据流分析 |
| 栈帧 | stack frame | 一次调用在栈上的记录，含局部变量与返回信息 |
| 异常表 | exception table | 把指令区间映射到异常处理入口的表 |
| 对象头 | object header | 对象起始处的元数据，含类型指针与标记位 |
| 隐藏类 | hidden class | 记录对象形状与属性偏移的元数据，V8 里叫 map |
| 垃圾回收 | garbage collection | 自动识别并回收不可达对象占用的内存 |
| 引用计数 | reference counting | 用指向对象的指针数目判断存活 |
| 标记清除 | mark and sweep | 从根遍历标记存活对象，再清扫未标记部分 |
| 复制式回收 | copying collection | 把存活对象搬到另一半空间，顺带整理 |
| 分代回收 | generational collection | 按对象年龄分区，频繁回收新生代 |
| 写屏障 | write barrier | 指针写入时执行的检查代码，维持回收不变式 |
| 卡表 | card table | 按固定大小记录脏区域的位图，用于跨代引用 |
| 三色标记 | tri-color marking | 用白灰黑三色描述标记进度的抽象模型 |
| 安全点 | safepoint | 可以安全暂停线程的位置，通常设在调用与回边 |
| 栈图 | stack map | 记录某位置哪些栈槽与寄存器存着指针的位图 |
| 分派 | dispatch | 解释器根据操作码跳转到对应处理代码 |
| 直接线程化 | direct threading | 字节码里直接存处理器地址的分派方式 |
| 内联缓存 | inline cache | 在执行点缓存类型判断结果，避免重复查找 |
| 多态内联缓存 | polymorphic inline cache | 缓存多种接收者类型并逐个比较的内联缓存 |
| 超指令 | superinstruction | 把常用指令序列合并成的一条指令 |
| 专用化解释器 | specializing interpreter | 按观测到的类型把通用指令换成专用版本的执行器 |
| 即时编译 | just-in-time compilation | 在运行期把热代码编译成机器码 |
| 分层编译 | tiered compilation | 按热度在解释、基线、优化几层之间迁移 |
| 栈上替换 | on-stack replacement | 把正在执行的解释帧换成编译帧 |
| 去优化 | deoptimization | 假设失效时把优化帧重建为解释帧 |
| 投机优化 | speculative optimization | 依据运行时假设做优化，并留下检查与退路 |
| 去虚拟化 | devirtualization | 把虚调用或接口调用改成直接调用 |
| 迹 | trace | 追踪编译记录下来的一条线性执行路径 |
| 元追踪 | meta-tracing | 追踪解释器本身来为被解释语言生成编译器 |
| 代码缓存 | code cache | 存放生成机器码的受限内存区域 |
| 本地接口 | foreign function interface | 虚拟机代码与本地机器码互调的约定 |
