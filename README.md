# 术语词库 Terms Atlas

> 人类不用背，agent 替你选词。
> Humans don't memorize jargon. Agents pick the right term.

**3262 个术语 · 28 个行业领域 · 常用 / 非常用 / 偏门三层**

每个行业都有自己的行话：说不出那个词，就提不出准确需求。Terms Atlas 把各行业的真实术语收成结构化词表，配上 agent 选用规则——你只说感觉，agent 负责翻译成专业语言。

## 30 秒上手（三种方式，任选其一）

### 方式一：直接把指令发给你的 agent（零安装）

复制 [SKILL.md](SKILL.md) 全文，粘贴给 ChatGPT / Claude / 任意 AI 对话，然后说你的需求。它会按规则选词，输出选词理由 + 中英专业表述 + 验收清单。

### 方式二：装成 Agent Skill（Claude Code / Cursor 等）

```bash
npx skills add Jorgut/terms-atlas
```

装好后不用记命令，正常说话就行：说“效果图高级一点”“接口稳定一点”，agent 会自己查词库选词。

### 方式三：命令行查词

```bash
git clone https://github.com/Jorgut/terms-atlas.git
cd terms-atlas
python3 tools/search.py 逆光
python3 tools/search.py --domain law --tier obscure
python3 tools/search.py --list-domains
```

## 它解决什么问题

| 你说的话 | agent 选的词 | 交付的表述 |
|---|---|---|
| 展厅效果图高级一点 | 轮廓逆光、长虹玻璃、环境光遮蔽 | 展品以轮廓逆光勾边，隔断用长虹玻璃，接触面加环境光遮蔽 |
| 接口稳定一点 | 幂等性、熔断、可观测性 | 接口保证幂等，下游加熔断与超时重试，提供日志/指标/链路追踪 |
| 店里想让人多停留 | 停留时长、打卡点、框景构图 | 以停留时长为指标，靠窗设框景打卡点 |

更多完整示例见 [examples.md](examples.md)。

## 词库结构

每词六个字段：

```json
{
  "zh": "轮廓逆光",
  "en": "Rim Light",
  "domain": "design-space",
  "tier": "uncommon",
  "definition": "从主体后侧勾勒边缘亮线的光。",
  "agent_hint": "主体与背景需要分离时用。"
}
```

三层收录：**常用 common**（保底沟通）· **非常用 uncommon**（显专业）· **偏门 obscure**（真行话，解决“说不出的那个细节”，不是编造）。

可选字段 `also_domains`：同一术语真实适用于多个领域时互指对方领域（如坪效 design-space ↔ hospitality-retail），不删词、不重复计数；`tools/search.py --domain` 会一并命中。数据完整性用 `python3 tools/validate.py` 全量校验（字段/层级/长度/重复键/also_domains 互指/domains 与 JSON 一致）。

## 28 个领域

| 领域 | 词数 | 领域 | 词数 |
|---|---|---|---|
| 建筑与室内 architecture-interior | 127 | 媒体与出版 media-publishing | 124 |
| AI 与数据 ai-data | 126 | 音乐与影视 music-film | 124 |
| 设计与空间 design-space | 125 | 体育与健身 sports-fitness | 124 |
| 软件工程 software-engineering | 125 | 旅游与酒店 travel-hotel | 124 |
| 医疗健康 healthcare | 125 | 汽车与交通 automotive-transport | 124 |
| 生物医药 biopharma | 125 | 航空航天 aerospace | 124 |
| 能源与环保 energy-environment | 124 | 产品与 CMF product-cmf | 121 |
| 教育 education | 124 | 物流与供应链 logistics-supply-chain | 121 |
| 法律 law | 120 | 农业与食品 agriculture-food | 120 |
| 游戏与动漫 games-anime | 120 | 金融与会计 finance-accounting | 119 |
| 时尚与美妆 fashion-beauty | 119 | 摄影与影像 photography-imaging | 118 |
| 房地产 real-estate | 118 | 化学与材料 chemistry-materials | 116 |
| 餐饮与零售 hospitality-retail | 115 | 工程与制造 engineering-manufacturing | 110 |
| 心理学 psychology | 50 | 人力资源 human-resources | 50 |

按领域阅读：[domains/](domains/) 目录，每领域一个 Markdown 文件。
全量数据：[data/terms.json](data/terms.json)，可直接被程序/agent 读取。

## 仓库结构

```
SKILL.md                  agent 指令（复制粘贴就能用）
skills/terms-atlas/       Agent Skill 安装包
data/terms.json           全量结构化词表（3262 词）
domains/*.md              28 个领域的人类可读词表
examples.md               三个行业的完整使用示例
tools/search.py           命令行查词（零依赖，--domain 含 also_domains）
tools/validate.py         全量数据校验（零依赖）
stats-report.md           收录统计与 QA 报告
```

## 路线图

- **v1（当前）**：28 领域、3262 词（常用 1298 / 非常用 1169 / 偏门 795）。全行业穷尽不可能一版完成——每个行业认真收都是几千词量级，v1 是结构与种子。
- **每日迭代**：每天自动扩词/质检/推送，词数持续增长；未覆盖领域（军事、保险精算、市场营销等）陆续补齐。
- **v2**：每词补案例与反例、提示词模板；跨领域多标签（2026-12-19 起以可选 also_domains 落地，先覆盖 12 组真同义跨领域词）；二级子领域拆分。

## 贡献

欢迎补词，尤其偏门行话。格式见 [CONTRIBUTING.md](CONTRIBUTING.md)：偏门词必须真实存在于该行业并附出处或使用场景，编造词会被拒绝。

## 许可

MIT。种子领域设计与空间来自《AI时代设计术语手册》的实践——叫不出名字，就提不出需求。
