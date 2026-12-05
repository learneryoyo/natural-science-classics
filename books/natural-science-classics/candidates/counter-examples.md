# 反例候选（counter-examples）

> 来源：《自然科学经典导引（第三版）》（桑建平主编，武汉大学出版社 2021）
> 提取范围：十篇编者导引 + 经典原文节选中"作者明确警告的失败模式、被否定的旧理论、方法论陷阱、编者自述的学科限度"
> 提取日期：2026-12-04 ｜ 共 20 条（ce01–ce20）
> 说明：凡属"学生发言但编者明确肯定"者，已在 summary 中标注，不与作者本人的警告混同。

```yaml
- id: ce01
  title: 用现代科学剪裁历史（时代错置）
  type: counter-example
  failure_kind: misreading
  source_chapter: 林德伯格《西方科学的起源》导引 + 第一章
  source_pages: 书页 51
  source_quote: |
    "我们必须避免一种危险。如果科学史家仅仅按照与现代科学的相似性来研究过去的
     做法和信念，将会导致严重歪曲。那样一来，我们不是对过去的实际情况作出反应，
     而是透过一个现代框架来考察它。"
  summary: |
    症状：拿到一份古代文本，先问"它符合现代科学吗"，符合就收编为"前身"，不符合就
    判为迷信或错误。为什么错：这样得到的不是过去的实际情况，而是现代框架的投影；
    被筛掉的部分恰恰是理解"我们如何变成现在这样"的关键。作者称之为"严重歪曲"，
    并要求"抵制诱惑，避免到历史中搜寻现代科学的例子或前身"。正确做法：用历史行动
    者自己的范畴、以尽可能宽的科学定义重建其做法与信念（具体操作归 framework）。
  guards: 科学划界与科学史判断的边界——"与现代科学相似"既不是"是科学"的充分条件，也不是必要条件。
  tags: [presentism, whig-history, historiography, boundary]
  task_ids: [task-01, task-02]

- id: ce02
  title: 把中世纪判为"科学黑暗期"
  type: counter-example
  failure_kind: misreading
  source_chapter: 《西方科学的起源》导引
  source_pages: 书页 43–44
  source_quote: |
    "以翔实的史料证据回答了若干我们看似拥有'唯一的正确答案'，但事实上可能并非
     如此的问题，例如'中世纪是不是一个在科学上长期无知和迷信的时期'？"
  summary: |
    症状：把公元 5—15 世纪整体判为"无知与迷信的一千年"，于是近代科学被叙述成一次
    凭空复活。为什么错：这是把"没有现代科学"误当成"没有对自然的研究"；林德伯格用
    史料显示中世纪存在连续的自然哲学、数学、医学传统，且是近代科学的直接来源。
    正确做法：把"连续还是断裂"当作需要查证的经验问题，而不是从结果倒推原因。
  guards: 划界判断中的"历史语境"维度——防止把"科学"悄悄等同于"近代科学"。
  tags: [middle-ages, continuity, whig-history, boundary]
  task_ids: [task-01]

- id: ce03
  title: 相对论=高深数学、常人不可懂
  type: counter-example
  failure_kind: misreading
  source_chapter: 《狭义与广义相对论浅说》导引
  source_pages: 书页 112
  source_quote: |
    "谈及爱因斯坦的相对论，大家往往第一反应是难，是高深的数学，是晦涩的理论，
     难以理解。"
  summary: |
    症状：一听"相对论"就归入"只有数学家能懂"的类别，于是不再检查它的前提。为什么
    错：狭义相对论的全部推论只由两条前提（惯性系等价、真空中光速不变）加初等数学
    推出，爱因斯坦本人就是为"具备相当于大学入学考试知识水平"的读者写的。真正难的
    不是数学，而是放弃"绝对同时性"这一直觉。正确做法：先复述两条前提，再逐条推结论。
  guards: 参照系转换能力的前置门槛——不要把"反直觉"误判为"不可理解"。
  tags: [relativity, intuition, misconception, boundary]
  task_ids: [task-09]

- id: ce04
  title: 拉马克式"一步适应"（用进废退）
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《物种起源》导引
  source_pages: 书页 162–163
  source_quote: |
    "拉马克的'用进废退'理论强调适应是一步完成，就是说变异一定是以适应为目的
     产生；而达尔文认为适应分两步才能达到。"
  summary: |
    症状：看到长颈鹿脖子长，就说"因为它要够高处的叶子，所以脖子变长了"——变异为
    满足需要而定向产生。为什么错：这仍是目的论，把"适应"当成变异的原因而不是结果；
    也无法解释大量无用、甚至有害的性状为何存在。达尔文的分野是"两步"：先有无向的
    可遗传变异，再由环境定向筛选。正确做法：把"为什么需要"改写成"哪一步被保留"。
  guards: 自然选择解释的边界——凡出现"为了…所以…"的性状起源叙述即报警。
  tags: [lamarckism, use-disuse, teleology, natural-selection]
  task_ids: [task-07]

- id: ce05
  title: 存在之链（物种不变 + 线性阶梯）
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《物种起源》导引
  source_pages: 书页 162
  source_quote: |
    "拉马克认为演化是没有间断的持续过程，这在一定程度上反映出他依然是'存在之链'
     思想的不典型的拥护者，而'存在之链'这一从古希腊时期就存在并延续的思想，其内核
     恰恰是物种不变。"
  summary: |
    症状：把生物排成"从低级到高级"的单一阶梯，认为每个物种在链上有固定位置，演化
    只是沿阶梯上行。为什么错：存在之链的内核是物种不变，它无法容纳灭绝、分支与并
    行演化；拉马克以动态方式解读它，仍是不典型的拥护者。正确做法：用分叉的生命之
    树（共同祖先 + 谱系）替代线性阶梯，进步不是必然方向。
  guards: 演化解释模板的边界——拒绝"进步/等级"叙事混入适应解释。
  tags: [chain-of-being, scala-naturae, progress, species-fixity]
  task_ids: [task-07]

- id: ce06
  title: 演化=纯随机
  type: counter-example
  failure_kind: misreading
  source_chapter: 《物种起源》导引
  source_pages: 书页 164
  source_quote: |
    "'随机论'同样承认变异广泛存在，但认为变异的保留或淘汰都是随机的，生物演化
     完全是随机性的结果。"
  summary: |
    症状：承认变异随机，就推论"演化整体是随机的""人的出现纯属偶然"。为什么错：
    随机论只对了前半句；变异无向，但选择有向——在给定时间与地理范围内，被保留的
    变异有利于生存，可定向累积。正确做法：把"变异来源（随机）"与"选择机制（非随
    机）"分开陈述，不能压缩成一句"演化是随机的"。
  guards: 自然选择解释的边界——防止把"随机变异"扩大为"随机演化"。
  tags: [randomness, selection, misconception]
  task_ids: [task-07]

- id: ce07
  title: 适应是完美的
  type: counter-example
  failure_kind: misreading
  source_chapter: 《物种起源》导引
  source_pages: 书页 164
  source_quote: |
    "我们会产生一种错觉——也是广泛存在的对达尔文理论的一种误读，即经过自然选择
     的适应是完美的。"
  summary: |
    症状：读到大量精巧的适应实例，就认为自然选择产出最优解；或反过来，用"某性状
    不够完美"来反驳演化。为什么错：完美论逻辑上自毁——若适应完美则无需再变异，而
    无可变异则选择失去前提；现实中适应是各性状相互妥协、在局部时空内取得最大生存
    概率的总和。正确做法：把适应读成"约束下的折中"，用"它比什么差、比什么好"评价。
  guards: 自然选择解释的边界——既防"完美论"，也防以"不完美"作为反驳。
  tags: [adaptation, perfectionism, misconception]
  task_ids: [task-07]

- id: ce08
  title: 把《物种起源》当作生命起源理论
  type: counter-example
  failure_kind: misreading
  source_chapter: 《物种起源》导引
  source_pages: 书页 165
  source_quote: |
    "对《物种起源》有一个常见误解，认为物种起源阐述的是关于生命起源的理论。"
  summary: |
    症状：用"生命最初如何从无到有"来检验或攻击《物种起源》，说它没解释第一个细胞
    所以不成立。为什么错：达尔文讨论的是已有生命之后的物种分化；他明确假定"地球生
    命之初有一个或数个独立的生命形式发生"，起源问题不在该书论域。正确做法：先界定
    理论的问题域（物种如何分化），再评价它在该域内的解释力；生命起源是另一个待检
    验的问题，不能拿"没回答未承诺回答的问题"判负。
  guards: 理论评价的边界——问题域错配会产生假失败。
  tags: [origin-of-life, scope, misconception]
  task_ids: [task-07]

- id: ce09
  title: 目的论解释：为适应而定向回应
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《物种起源》导引
  source_pages: 书页 163–164
  source_quote: |
    "自然选择理论使生物学摆脱了'目的论'，生物不是定向地对环境变化做出直接回应
     来达到适应的目的，而是自然选择保留了具有适应性特征的生物。"
  summary: |
    症状：用"生物为了适应环境而发生变化"解释性状，把目的当作原因。为什么错：目的论
    只是把待解释项重述一遍，没有给出产生机制；它在生物学中已被"无向变异 + 定向保
    留"替代。正确做法：把"为了 X"改写成"具有 Y 变异的个体留下了更多后代"，并检查
    改写后是否仍能推出原现象。
  guards: 四因/目的论识别能力的边界——凡解释不含选择步骤，即未完成。
  tags: [teleology, explanation, natural-selection]
  task_ids: [task-04, task-07]

- id: ce10
  title: 混合遗传理论
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《DNA：生命的秘密》导引
  source_pages: 书页 216
  source_quote: |
    "根据当时流行的混合遗传理论，父母的性状混合后传递给后代，后代的性状和种类会
     趋向于单一……因此自然选择缺乏物质基础。"
  summary: |
    症状：认为父母性状像颜料一样混合后传给孩子，后代变异逐代"稀释"、趋向单一。为
    什么错：若遗传是混合，变异会被迅速抹平，自然选择就没有可持续的素材，达尔文理
    论在物质上不成立；孟德尔显示遗传因子独立分离、自由组合，隐性信息不会丢失。正
    确做法：把遗传建模为离散因子的传递，而非连续流体的掺和。
  guards: 遗传/演化解释的边界——凡以"融合"解释遗传，即退回已被否定的模型。
  tags: [blending-inheritance, mendel, heredity]
  task_ids: [task-11]

- id: ce11
  title: 以"信息容量"直觉判定蛋白质为遗传物质
  type: counter-example
  failure_kind: methodological-trap
  source_chapter: 《DNA：生命的秘密》导引
  source_pages: 书页 218
  source_quote: |
    "当时科学家普遍认为，蛋白质可以提供多样化的信息组成方式，显然更适合承担编码
     生命复杂信息的重任。……这一观点因为和学界的主流观点相悖，一段时间内并没得到
     认可，艾弗里也因此错失诺贝尔奖。"
  summary: |
    症状：由"20 种氨基酸比 4 种碱基更能编码复杂信息"推出遗传物质必是蛋白质；转化
    实验反证出现后仍长期不采信。为什么错：这是用先验合理性替代判决性实验，用共识
    人数替代证据强度。正确做法：让"谁能携带并传递信息"由肺炎双球菌转化、噬菌体标
    记等可重复实验裁决，而不是由组成成分的多样性来猜。
  guards: 证据权重判断的边界——共识与直觉不能压过可重复实验。
  tags: [consensus, evidence, avery, protein-vs-dna]
  task_ids: [task-11]

- id: ce12
  title: 泡令的三链螺旋
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《DNA：生命的秘密》导引
  source_pages: 书页 219
  source_quote: |
    "他现在将挑战DNA的结构并率先提出了三链螺旋模型。遗憾的是，这次幸运之神没有
     眷顾泡令——他竟然搞错了脱氧核糖核酸的基本化学性质。"
  summary: |
    症状：顶级结构化学家凭构建 α 螺旋的成功经验外推，提出 DNA 三链模型，却搞错了
    核酸最基本的化学性质。为什么错：模型再优雅，若与基本化学约束冲突即不成立；权
    威既往的成功率不构成新领域的担保。正确做法：先核对最基础的物质化学性质与衍射
    数据，再谈构型；把"谁的数据"与"谁的声望"分开。
  guards: 公理化/模型构建能力的边界——前提事实错误时，演绎再漂亮也无效。
  tags: [pauling, triple-helix, authority, model-building]
  task_ids: [task-05, task-11]

- id: ce13
  title: 忽视反常证据、迷信教科书
  type: counter-example
  failure_kind: methodological-trap
  source_chapter: 《DNA：生命的秘密》第二章原文（沃森）
  source_pages: 书页 255
  source_quote: |
    "在错误的核酸化学教科书误导下，我连续两个星期毫无进展。"
  summary: |
    症状：沃森把碱基放在外侧、骨架在内的模型坚持了两周；诺丁汉大学的一手化学证据
    要求碱基以氢键配对，他自认"这项证据一直被我忽略"，原因是教科书如此写。为什么
    错：把权威文本置于一手实验证据之上，导致模型与数据长期不兼容却找不到症结。正
    确做法：当模型与硬证据冲突时先改模型、再怀疑证据；教科书内容应记为待核项而非
    前提。
  guards: 模型检验的边界——权威引文不能替代数据核对。
  tags: [textbook-authority, anomaly, watson, model-revision]
  task_ids: [task-11]

- id: ce14
  title: 行为主义否认意识可研究
  type: counter-example
  failure_kind: superseded-theory
  source_chapter: 《惊人的假说》导引
  source_pages: 书页 268
  source_quote: |
    "20世纪初，以华生为代表的行为主义心理学家却对意识的研究持负面的看法。……
     他们认为，人的行为取决于外界刺激的强度，只要能够找到刺激和反应之间的规律性
     联系，就可以对人的行为进行预测和控制。"
  summary: |
    症状：把"可观察的行为"定为唯一合法对象，宣布意识与主观感受不可研究，只做刺
    激—反应。为什么错：这不是证明了意识不存在，而是把方法限制误当成本体结论，使
    一整代心理学放弃了对内部过程的机制追问。正确做法：把"不可观察"改写为"需要间
    接指标 + 实验设计"，用可检验构念（如 NCC）推进，而不是取消问题。
  guards: 可检验性判定的边界——"当前测不到"不等于"原则上不可研究"。
  tags: [behaviorism, consciousness, eliminativism, boundary]
  task_ids: [task-08]

- id: ce15
  title: "眼见为实"
  type: counter-example
  failure_kind: misreading
  source_chapter: 《惊人的假说》导引
  source_pages: 书页 269
  source_quote: |
    "第三章'看'，对'眼见为实'这一判断提出了质疑，用大量的图片案例说明了一个事实
     '看是一个建构的过程'，是大脑依据先前经验和眼睛提供的信息对事物做出的解释。"
  summary: |
    症状：把知觉当作对世界的直接读取，认为"我看到的就是这样"，并以此作为不容置疑
    的证据。为什么错：视觉是大脑依据先验经验对输入信息的建构，存在盲点填充、错觉、
    双眼竞争等大量反例；"看"本身是需要解释的过程，不是解释的起点。正确做法：区分
    "刺激输入"与"知觉内容"，把后者当作待解释的产物。
  guards: 意识/知觉研究的前提——不能拿知觉结论当未经中介的证据。
  tags: [perception, construction, naive-realism]
  task_ids: [task-08]

- id: ce16
  title: 过早下精确定义
  type: counter-example
  failure_kind: methodological-trap
  source_chapter: 《惊人的假说》导引（克里克）
  source_pages: 书页 271
  source_quote: |
    "最好先不要给它下精确的定义，因为过早下定义是危险的，在对这一问题有较深入的
     了解之前，任何正式的定义都有可能引起误解或过分的限制。"
  summary: |
    症状：研究一开始就要求给出"意识"的严格定义，定义不清就不许开工，争论停在语义
    层面。为什么错：机制未明时的正式定义会引入误解、并把后续发现排除在定义之外；
    克里克的做法是先以粗略共识划定范围、再以视觉为突破口逼近。正确做法：先给"工
    作性范围 + 明确排除项"，把定义当作研究的结果而非入场券。
  guards: 概念界定能力的边界——定义是工具，不是开工许可。
  tags: [definition, premature-precision, methodology]
  task_ids: [task-08]

- id: ce17
  title: 把神经相关物当作因果解释
  type: counter-example
  failure_kind: methodological-trap
  source_chapter: 《惊人的假说》导引
  source_pages: 书页 274
  source_quote: |
    "视觉形成与大脑相应区域神经元的活动是一种依存的相关，还是具有既定连接的因果，
     这一问题仍然需要进一步探究。"
  summary: |
    症状：发现某脑区在某种意识内容出现时激活，就宣布"找到了意识的机制"。为什么错：
    相关只说明共同出现，不能排除伴随现象、下游结果或第三变量；克里克本人只承诺寻
    找 NCC（神经关联物），并未承诺因果。正确做法：在相关之外要求干预证据（损毁、
    刺激、时序），并说明相关方向。
  guards: 还原论解释的边界——相关→因果的跳跃正是"难问题"未被触动的标志。
  tags: [correlation-causation, ncc, reductionism]
  task_ids: [task-08, task-12]

- id: ce18
  title: 所谓"科学破产"论
  type: counter-example
  failure_kind: misreading
  source_chapter: 《科学与假设》导引（庞加莱）
  source_pages: 书页 401
  source_quote: |
    "外行人看到科学理论多么短命而备受冲击。……他们得出结论说，这些理论是完全无
     用的。这就是他们所谓的科学破产。他们的怀疑论是肤浅的。"
  summary: |
    症状：看到旧理论被新理论取代、"废墟堆积在废墟之上"，就断言科学理论只是时髦、
    科学没有进步。为什么错：这是只看理论的"寿命"而不看其"功能"——被推翻的理论仍
    保留关系与结构，新定律以更高概率接替旧定律，进步是逼近而非累积永恒真理。正确
    做法：评价理论时问"它保留了什么、被什么更精确的定律替代"，而不是问"它是否永真"。
  guards: 理论更替评价的边界——防止相对主义从"可错"滑向"无用"。
  tags: [science-war, relativism, theory-change, poincare]
  task_ids: [task-10]

- id: ce19
  title: 用精确度判断体系优劣
  type: counter-example
  failure_kind: methodological-trap
  source_chapter: 《科学与假设》导引
  source_pages: 书页 402
  source_quote: |
    "我们不能只根据是否精确就判断哪一种体系是对的，精确度只能用来辅助修正一个
     理论；而对于不同体系本身，我们必须平等地看待它们。"
  summary: |
    症状：比较地心说与日心说时只比预测误差，误差小者判为"更真"；或反过来，因早期
    日心说误差更大而否认其进步。为什么错：精确度只能用于修正某一理论内部，不能给
    不同体系排序；几何/框架的选择是约定问题，问"哪个为真"没有意义。注意此语出自课
    程研讨中的学生发言，编者评为"值得鼓励的思考方式"，属编者肯定而非其本人原创。
    正确做法：把"证据、约定、便利、遗留"分栏评价，精确度只入"证据"一栏。
  guards: 理论更替/约定判断的边界——单一指标不能替代多维评价。
  tags: [precision, convention, geo-heliocentrism, incommensurability]
  task_ids: [task-10]

- id: ce20
  title: 把"易问题"的进展当成意识问题已解决
  type: counter-example
  failure_kind: acknowledged-limit
  source_chapter: 《惊人的假说》导引
  source_pages: 书页 274
  source_quote: |
    "而目前从神经生物学对意识的研究来看，对于'难问题'的回答仍旧没有实质性突破。"
  summary: |
    症状：把神经关联、同频振荡、注意机制等"易问题"的进展，当成意识问题整体已被解
    决，宣称"意识就是神经元活动"已获证明。为什么错：易问题只解释功能与机制，"大脑
    物理过程如何产生主观感受"（难问题）仍无实质突破；克里克本人也说意识的某些方面
    "完全有可能是科学所不能解释的"。正确做法：分开报告"已解释的机制"与"未解释的感
    受"，把后者标为开放问题而非已消解。
  guards: 还原论/心身问题能力的边界——机制解释的成功不能自动覆盖主观性。
  tags: [hard-problem, consciousness, reductionism, limit]
  task_ids: [task-08, task-12]
```
