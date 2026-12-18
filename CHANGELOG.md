# Changelog

## 2026-12-18 扩词

- 新增心理学 psychology、人力资源 human-resources 两个未覆盖领域，各 50 词（常用 20 / 非常用 17 / 偏门 13）
- 总词数 3162 → 3262，领域 26 → 28，三层 1298 / 1169 / 795

## 2026-12-17 质检

- 抽查 aerospace / agriculture-food / ai-data 偏门层各 10 条，均为真实术语
- 19 条层级修正（偏门→非常用），4 条译法/解释修正；总词数仍 3162，三层 1258 / 1135 / 769

## v1.1.0 — 2026-12-16

- README 重写：30 秒上手（粘贴指令 / npx skills add / 命令行查词）、效果对照表、26 领域词数表
- 新增 examples.md：设计空间、餐饮零售、软件工程三个完整示例
- 新增 tools/search.py：零依赖命令行查词
- 新增 skills/terms-atlas/ Agent Skill 安装包与 CONTRIBUTING.md
- 许可确定为 MIT

## v1.0.0 — 2026-12-16

- 首版发布：3162 词、26 个一级领域、常用/非常用/偏门三层
- data/terms.json 全量结构化词表 + domains/ 按领域词表 + SKILL.md agent 指令
