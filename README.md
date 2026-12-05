# 自然科学经典导引 · 科学思维 Skill

读科学经典时，从一句主张走到结论，中间用了哪些前提？这个中文 skill 从桑建平主编的《自然科学经典导引（第三版）》提炼出 11 张方法卡，供 Codex 或 Claude Code 在分析文本、检视假设和解释科学现象时按需调用。

## 安装到 Codex

在 Windows PowerShell 中运行以下命令。私有仓库需要先用有访问权限的账号登录 GitHub CLI。

```powershell
gh repo clone learneryoyo/natural-science-classics
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse ./natural-science-classics/natural-science-classics "$HOME/.agents/skills/"
```

开启新的 Codex 对话，输入下面的例子。若使用 Claude Code，将同一个 `natural-science-classics` 子目录复制到项目的 `.claude/skills/` 即可。

> 用 $natural-science-classics 分析这句话：“长颈鹿为了吃到高处的叶子，脖子就逐代变长了。”指出哪一步把目的当成原因，再用自然选择重写这段解释，并列出需要哪些证据。

## 可以拿它做什么

| 阅读或写作时遇到的问题 | 可调用的方法 |
| --- | --- |
| 这段文字凭什么推出结论？它提出的是哪类科学主张？ | 论证链重建、科学划界 |
| 哪些结论依赖这条公设？替换假设以后还成立吗？ | 公理化体系重建、假设分类与处置 |
| 换一个观察者，哪些物理量会变？新理论保留了旧理论的哪些结果？ | 参照系与不变量、理论更替评价 |
| 怎样解释适应性？一句“为了生存”省略了哪些机制？ | 自然选择解释、目的论识别与机制替换 |
| 分子信息在哪一步传递？较低层次的机制能解释到哪里？ | 分子信息流定位、层次解释与还原论边界 |
| 怎样把一个感兴趣的大问题缩成可研究的题目？ | 研究选题四问 |

可以直接在 GitHub 上阅读。[方法索引](natural-science-classics/references/capability-index.md)列出各张卡片，[论证链重建](natural-science-classics/references/capabilities/argument-reconstruction.md)展示怎样把一段文字拆成主张、理由、隐含前提与限度。

## 来源与许可

此仓库收录可安装的 skill，入口为 [SKILL.md](natural-science-classics/SKILL.md)。方法卡中的教材引文附有出处，权利归原权利人所有。项目自身内容沿用 MIT 许可。完整的提炼过程见[整书导读](books/natural-science-classics/DIGEST.md)，测试范围与结果见[评测记录](books/natural-science-classics/test-results.md)，许可范围见 [LICENSE](LICENSE)。
