# 术语表

下表按中文术语的拼音顺序排列，第三列是它在书中的用法，不是严格定义。

::: {.tabcap}
表 A-1　术语中英对照
:::

| 中文 | 英文 | 书中用法 |
| --- | --- | --- |
| 变型 | variance | 容器与函数的类型参数在子类型下如何变化 |
| 参数多态 | parametric polymorphism | 一份代码对类型参数统一处理 |
| 参数依赖查找 | argument-dependent lookup | C++ 按实参类型所在命名空间补充查找 |
| 策略性归咎 | blame | 渐进类型里把运行期类型错误归给标注过的一方 |
| 出现检查 | occurs check | 合一时排除 α = α → int 这类无限类型 |
| 单态化 | monomorphization | 为每组类型实参各生成一份代码 |
| 动态作用域 | dynamic scoping | 名字可见性由运行时调用链决定 |
| 断言式 | judgment | 形如 Γ ⊢ e : T 的断言 |
| 泛化 | generalization | 把类型里的自由变量全称量化 |
| 符号表 | symbol table | 记录名字与声明对应关系的表 |
| 副作用 | side effect | 函数除返回值之外对外部状态的影响 |
| 合一 | unification | 通过解类型方程求最一般替换 |
| 环境 | environment | 从名字到类型的映射，记作 Γ |
| 会话类型 | session type | 用类型描述通信参与方的交互序列 |
| 渐进类型 | gradual typing | 部分标注、部分动态，交界处插入检查 |
| 具体化 | reification | 泛型类型实参在运行时保留 |
| 可靠性（健全性） | soundness | 通过检查的程序不会出现类型层面的故障 |
| 类型擦除 | type erasure | 编译期检查后抹掉类型实参 |
| 类型推导 | type inference | 从用法反推类型，减少手写标注 |
| 类型状态 | typestate | 把对象所处状态编码进类型 |
| 名字改编 | name mangling | 把重载、命名空间等信息编进链接符号名 |
| 名字解析 | name resolution | 把名字落到唯一一条声明上 |
| 逆变 | contravariant | 参数位置上的子类型方向相反 |
| 判断式 | judgment | 关于类型或良构性的断言 |
| 声明 | declaration | 告知存在与形状，不分配存储 |
| 双向类型检查 | bidirectional type checking | 推导与检查两种模式交替使用 |
| 替换 | substitution | 把类型变量映射到具体类型 |
| 图灵完备 | Turing completeness | 模板元编程等机制的表达能力边界 |
| 完备性 | completeness | 不会拒绝本来安全的程序 |
| 线性类型 | linear type | 值必须恰好使用一次的类型规则 |
| 协变 | covariant | 子类型方向与容器、函数一致 |
| 效果系统 | effect system | 在类型上标注函数产生的副作用 |
| 依赖类型 | dependent type | 类型中可以出现值 |
| 约束 | constraint | 类型参数必须满足的性质 |
| 遮蔽 | shadowing | 内层同名声明遮住外层 |
| 重载决议 | overload resolution | 从多个同名函数中选出唯一可行者 |
| 子类型 | subtyping | 一种类型的值可以用在另一种类型的位置 |
| 作用域 | scope | 决定名字在何处可见的范围 |

书里出现的 `Γ`、`⊢`、`α`、`<:` 这些符号只在解释规则时使用，不构成形式系统。
