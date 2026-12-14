# 术语中英对照

::: {.tabcap}
表 A-1　本册出现的术语与常见英文写法
:::

| 中文 | 英文 | 简要说明 |
| --- | --- | --- |
| 词法分析 | lexical analysis | 把字符流切成记号的过程，也叫扫描 |
| 扫描器 | scanner, lexer | 执行词法分析的程序 |
| 记号 | token | 扫描器的输出，由类型和附加信息组成 |
| 词素 | lexeme | 记号在源文本里对应的那段字符 |
| 模式 | pattern | 描述一类词素的正则表达式 |
| 最长匹配 | longest match | 每次取能构成合法记号的最长前缀 |
| 正则表达式 | regular expression | 由并、连接、闭包三种运算构成的描述工具 |
| 有限自动机 | finite automaton | 用有限状态识别字符串的机器 |
| 非确定的有限自动机 | nondeterministic finite automaton, NFA | 同一符号可有多条出边，还可走空边 |
| 确定的有限自动机 | deterministic finite automaton, DFA | 每个状态每个符号至多一条出边 |
| Thompson 构造 | Thompson construction | 由正则表达式拼出 NFA 的算法 |
| 子集构造法 | subset construction | 把 NFA 转成 DFA 的算法 |
| DFA 最小化 | DFA minimization | 合并等价状态，得到状态最少的 DFA |
| 泵引理 | pumping lemma | 证明某个语言不是正则语言的工具 |
| 上下文无关文法 | context-free grammar | 产生式左部只有一个非终结符的文法 |
| 终结符 | terminal | 出现在记号流里的符号 |
| 非终结符 | nonterminal | 只作为中间概念的符号 |
| 产生式 | production | 形如 A → α 的改写规则 |
| 推导 | derivation | 从开始符号逐步展开得到句子的过程 |
| 语法树 | parse tree, syntax tree | 推导过程对应的树形结构 |
| 二义性 | ambiguity | 一个句子对应两棵不同的语法树 |
| 巴科斯范式 | Backus-Naur Form, BNF | 描述上下文无关文法的经典记法 |
| 扩展巴科斯范式 | Extended BNF, EBNF | 加入可选、重复、分组等元符号的 BNF |
| Chomsky 层级 | Chomsky hierarchy | 按产生式限制划分的四层文法体系 |
| FIRST 集 | FIRST set | 一个符号串能推出的所有首终结符 |
| FOLLOW 集 | FOLLOW set | 可能紧跟某个非终结符的终结符集合 |
| 递归下降 | recursive descent | 每个非终结符对应一个函数的分析方式 |
| 左递归 | left recursion | 产生式右部以自身开头，自顶向下会死循环 |
| 移进 | shift | 把输入的下一个记号压入分析栈 |
| 归约 | reduce | 把栈顶一段符号替换成产生式左部 |
| 句柄 | handle | 当前最应该被归约的那一段 |
| 活前缀 | viable prefix | 分析栈内容始终是它的前缀 |
| 项 | item | 产生式加圆点，表示已匹配到哪个位置 |
| 移进归约冲突 | shift-reduce conflict | 同一格子里既要移进又要归约 |
| 错误恢复 | error recovery | 报错之后继续分析，以便一次报出多个错误 |
| 抽象语法树 | abstract syntax tree, AST | 去掉语法细节、只保留结构的树 |
| 具体语法树 | concrete syntax tree, CST | 保留注释与空白的无损语法树 |
| 解析表达式文法 | parsing expression grammar, PEG | 用有序选择定义语法，天然无二义 |
| 增量解析 | incremental parsing | 编辑之后只重建受影响的部分 |
