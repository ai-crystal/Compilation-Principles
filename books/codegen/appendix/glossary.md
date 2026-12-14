# 附录　术语中英对照

表里的英文是书里用到的主要形式，个别术语在文献中另有叫法，括号里给出常见的另一种。释义只求把人拽回上下文，不求完整定义。

::: {.tabcap}
表 A-1　术语中英对照
:::

| 中文 | 英文 | 释义 |
| --- | --- | --- |
| 中间表示 | intermediate representation | 前端与后端之间的程序形式，不绑定具体机器 |
| 指令选择 | instruction selection | 决定用哪些机器指令实现一段中间代码 |
| 寄存器分配 | register allocation | 把虚拟值映射到有限物理寄存器，不够的放栈上 |
| 指令调度 | instruction scheduling | 在不违反依赖的前提下调整指令执行顺序 |
| 栈帧 | stack frame | 一次函数调用在栈上占的那片内存 |
| 目标描述文件 | machine description | 声明指令、寄存器与编码的机器相关知识文件 |
| 合法化 | legalization | 把目标不支持的指令和类型改写成支持的组合 |
| 树覆盖 | tree covering | 用一组瓦片铺满表达式树，每块瓦片一条指令 |
| 瓦片 | tile | 树覆盖中的一块匹配模式，对应一条机器指令 |
| 窥孔优化 | peephole optimization | 在小窗口内把指令序列替换成更短的等价序列 |
| 活跃区间 | live range | 一个值从定义到最后一次使用的指令范围 |
| 干扰图 | interference graph | 活跃区间重叠的值之间连边的图 |
| 图着色 | graph coloring | 给干扰图节点分配颜色，相邻不同色 |
| 溢出 | spilling | 把寄存器放不下的值挪到栈上，用时再读回 |
| 重物化 | rematerialization | 用重算代替从栈上读回一个值 |
| 线性扫描 | linear scan | 按活跃区间起点顺序扫描的快速分配算法 |
| 合并 | coalescing | 让搬移的两端共用寄存器，从而删掉搬移 |
| 软件流水 | software pipelining | 让不同循环迭代的指令重叠执行 |
| 调用约定 | calling convention | 参数、返回值与寄存器保存责任的约定 |
| 应用二进制接口 | application binary interface | 调用约定、数据布局与符号规则的合集 |
| 调用者保存 | caller-saved | 调用前由调用者自己保存的寄存器 |
| 被调用者保存 | callee-saved | 被调用者要用就必须先保存并恢复的寄存器 |
| 红区 | red zone | 栈指针之下不被信号打断的固定区域 |
| 可变参数函数 | variadic function | 参数个数和类型在运行时才确定的函数 |
| 栈展开 | stack unwinding | 沿调用栈逐层恢复寄存器状态的过程 |
| 尾调用 | tail call | 把调用者的栈帧直接交给被调用者的调用 |
| 汇编器 | assembler | 把汇编文本翻译成目标文件的程序 |
| 目标文件 | object file | 未链接的机器码容器，含符号表与重定位表 |
| 重定位 | relocation | 链接时按符号地址修补指令中的占位字段 |
| 静态链接 | static linking | 把库代码复制进可执行文件的链接方式 |
| 动态链接 | dynamic linking | 运行时才加载共享库并解析符号的方式 |
| 全局偏移表 | global offset table | 存放外部符号地址、由加载器填充的数组 |
| 过程链接表 | procedure linkage table | 跳向共享库函数的桩代码，支持惰性绑定 |
| 加载器 | loader | 把可执行文件映射进内存并完成重定位的程序 |
| 位置无关可执行文件 | position independent executable | 可加载到任意地址、配合地址随机化的可执行文件 |
| 地址空间布局随机化 | address space layout randomization | 每次运行随机化各段基址的加固手段 |
| 单指令多数据 | single instruction multiple data | 一条指令同时处理一批数据通道 |
| 分歧 | divergence | 同一 warp 内线程走不同分支，只能分时执行 |
| 内存模型 | memory model | 规定哪些访存重排被允许的规则 |
| 原子操作 | atomic operation | 不可分割的读改写，多线程下不会被打断 |
