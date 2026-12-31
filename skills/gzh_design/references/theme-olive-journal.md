# 公众号排版组件库 —— 橄榄手记

> **使用说明**：本组件库为「橄榄手记」主题，所有组件使用**内联样式**，可直接复制粘贴到微信公众号编辑器。本文件保留设计变量、组件索引、每篇必用的核心组件（1、2、3、10、19、28）、骨架、配方与映射规则；其余组件的完整 HTML 在文末 Detail Files 所列详情文件中，选定后打开取用。
>
> **设计风格**：内刊/编辑部手记质感——米白纸感底 + 墨黑强调 + 橄榄灰边框，橙色作画龙点睛的强调色，陶土棕作次强调/进行中状态色。信息密度偏高、分节形式多样（刊头条/期号徽章/前导词标题交替使用），适合系统性说明文档、深度评测、案例复盘一类内容，气质克制、理性、略带"内部资料"的严肃感。
>
> **公众号平台限制须知**：
> - ❌ 不支持 `<style>`/`<script>`、CSS class/id、`position:fixed/absolute`、`float`、`@media`/`@keyframes`、`display:grid`
> - ✅ 支持内联 `style`、`display:flex`（含 `gap`）、`box-shadow`、`border-radius`、`<svg>`（流程图/图标，微信支持）、`<section>/<p>/<span>/<strong>/<img>/<h3>/<h4>/<figure>/<figcaption>/<hr>/<ul>/<li>` 等基础标签
>
> **WeChat 兼容铁律**（本主题组件全部已按此写好，改动时必须遵守）：
> - 原始设计稿里出现的 `id="block-*"`、`class="..."`、`display:grid` 均已在下方组件中清除/替换为 `display:flex`，新增组件时同样不能带这三样
> - 行内代码一律用 `<span>` 模拟（不用 `<code>` 标签），风格与通用库 1c 保持同源
> - 图片一律只保留 `src`/`alt`/`style`，不要带 `class`/`data-ratio`/`data-w`/`data-imgqrcoded` 等编辑器内部属性
> - 流程示意图（组件 23）内文字用 SVG `<tspan leaf="">` 而非 `<span leaf="">`——SVG 是原子渲染，不受微信富文本重排影响，校验脚本可能仍会把这几处计入"未包裹"warning，属已知误报，可忽略

---

## 设计变量速查表

```
主题墨色（强调/CTA/深底）：      #1e1f23
标题色：                       #23251d
正文色：                       #4d4f46
次要文字：                     #65675e
弱化文字：                     #9ea096
边框/分隔线：                   #bfc1b7
米白背景：                     #fdfdf8
浅橄榄灰背景：                   #eeefe9
标签浅底：                     #e5e7e0
强调橙（关键词下划线/前导词/CTA）： #ed7b2f
陶土棕装饰（进行中/次强调）：       #d4c9b8（配边框 #b17816）
正文字号：                     14px
正文行高：                     1.9
全局行高：                     1.75
最大宽度：                     677px
容器内边距：                   8px
区块间距：                     margin-top: 24px（首块头图卡除外）
圆角：                         6px（统一小圆角，不用大圆角）
阴影：                         整体几乎无阴影，靠边框 + 色块分层，仅头图卡的插画占位区可有极轻装饰
```

字体栈：`'IBM Plex Sans',-apple-system,system-ui,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif`

**正文关键词下划线**（对应 theme-index"正文下划线 CSS"列）：`border-bottom:2px solid #ed7b2f;font-weight:600;color:#23251d;`。

---

## 组件索引（4–9、11–18、20–27、29–34 在详情文件）

核心组件 1、2、3、10、19、28 的完整 HTML 在本文件下方。其余组件先按此表选定，再打开对应详情文件取 HTML（见文末 Detail Files）。

| 组件 | 用途（可替换字段见详情文件各组件） |
|---|---|
| 4 内刊标签条 masthead-minimal-label | 轻量分节条，期号/存档标记、小节过渡 |
| 5 暗色标题条 masthead-black-strip | 重量级强调分节，专题/特辑开篇，全文 ≤1–2 处 |
| 6 期号徽章条 masthead-issue-badge | 圆形编号徽章+说明，子章节/专题起始 |
| 7 步骤内联标题 step-heading-inline | 教程步骤小标题，Step 药丸+标题一行 |
| 8 强调标题 highlight-title | 三级标题，荧光笔底纹，核心论点小标题 |
| 9 前导词标题 kicker-title | Kicker+标题+进度，系列文章分节 |
| 11 行内代码段落 inline-code-paragraph | 整句突出一小段代码/命令/字段名 |
| 12 新旧对照段落 before-after-paragraph | 术语变更/观点修正/版本对比一句话 |
| 13 无序列表 bullet-list-basic | 简单并列条目（两层结构用 24） |
| 14 编者按 editors-note | 深色标题条+浅底正文，提醒/背景/开篇引言卡 |
| 15 重点观点卡 key-point-card | 段落级重点，橙色下划线扣题 |
| 16 分割线 divider-solid | 实线分割，章节内轻量切分 |
| 17 分割点 divider-dots | 三色点分隔，情绪/生活类段落间隔 |
| 18 通栏图片 media-full-bleed-image | 无说明通栏大图，负边距出血 |
| 20 图表占位卡 chart-card | 图表占位区；有真实图表图时换成组件 19 的图片写法 |
| 21 对比摘要卡 compare-summary | 二元对比 A vs B，深/浅两栏 |
| 22 精简对照表 compare-table-lite | flex 仿表格的数据对照，最后一行不带 border-bottom |
| 23 流程示意图 flow-diagram | SVG 输入→处理→结果示意，节点文字按实际流程改写 |
| 24 条目列表卡 item-list-card | 标题+说明两层并列条目，圆点色 #ed7b2f/#4d4f46 轮换 |
| 25 常见问题列表 faq-listing | 编号+问题一行式 FAQ，不展开答案；多于 2 条时仅最后一条加 border-bottom |
| 26 案例时间线 case-timeline | 单案例展开：CASE 标签、行业/规模、描述、配图、结果；无配图删图片区，末个案例去掉竖线 flex/min-height |
| 27 信任墙 summary-logo-wall | Logo/来源墙，3 个一行自动换行，数量可增减 |
| 29 路线胶囊组 roadmap-pills | 阶段胶囊，浅底默认/陶土棕进行中/墨黑终态 |
| 30 暗色摘要分栏 dark-summary-split | 深底左右分栏：左结论、右下一步，复盘收束 |
| 31 暗色摘要边框 dark-summary-outline | 深底反白内边框金句收束，全文 ≤1 处、只在结尾 |
| 32 摘要横幅条 frontpage-summary-strip | 一句话结论横幅，轻量收束 |
| 33 作者签名条 author-signature | 圆形字头像+一行签名，引语归属/结尾署名 |
| 34 结尾内容块 ending-content | 编号式结尾标题+两段收尾+高亮总结框，信息量最大 |

---

## 组件 1 全局容器

```html
<section style="max-width:677px;margin:0 auto;padding:8px;box-sizing:border-box;background:#fdfdf8;color:#4d4f46;font-family:'IBM Plex Sans',-apple-system,system-ui,'PingFang SC','Hiragino Sans GB','Microsoft YaHei',sans-serif;line-height:1.75;">

  <!-- 所有组件放在这里，第一个子元素是组件 2 头图卡，其余组件均自带 margin-top:24px -->

</section>
```

---

## 组件 2 头图卡 hero-card

**用途**：文章开篇头图区，内刊风格：顶部标签+日期条，主标题+强调词，侧边配一枚手绘风占位插画，底部深色摘要条收尾。整篇文章唯一一处、放在最前面，不设 `margin-top`。

**可替换字段**：`{{内刊标签}}` `{{日期}}` `{{旧标题占位}}`（可选，删除线小字，无需要时整行删除）`{{主标题}}` `{{强调词}}` `{{副标题说明}}` `{{底部摘要}}` `{{标签1}}` `{{标签2}}`

```html
<section style="background:#fdfdf8;border:1px solid #bfc1b7;border-radius:6px;overflow:hidden;font-family:'IBM Plex Sans',-apple-system,system-ui,sans-serif;">
  <section style="padding:28px 24px 22px;">
    <section style="display:flex;align-items:center;gap:8px;margin-bottom:22px;">
      <span style="width:8px;height:8px;background:#1e1f23;border-radius:50%;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
      <span style="font-size:10px;font-weight:700;letter-spacing:3px;color:#65675e;"><span leaf="">{{内刊标签}}</span></span>
      <span style="flex:1;height:1px;background:#bfc1b7;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
      <span style="font-size:10px;color:#9ea096;font-weight:500;font-variant-numeric:tabular-nums;"><span leaf="">{{日期}}</span></span>
    </section>
    <section style="display:flex;align-items:stretch;gap:18px;">
      <section style="flex:1;min-width:0;">
        <p style="font-size:14px;color:#9ea096;margin:0 0 8px;letter-spacing:0.3px;text-decoration:line-through;"><span leaf="">{{旧标题占位}}</span></p>
        <p style="font-size:24px;font-weight:800;color:#23251d;margin:0 0 10px;line-height:1.15;letter-spacing:-0.75px;">
          <span leaf="">{{主标题}}</span><span style="color:#4d4f46;"><span leaf="">&nbsp;·&nbsp;</span></span><span style="border-bottom:3px solid #e5e7e0;"><span leaf="">{{强调词}}</span></span>
        </p>
        <section style="display:flex;align-items:center;gap:4px;margin-bottom:12px;">
          <span style="width:22px;height:3px;background:#1e1f23;border-radius:2px;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
          <span style="width:8px;height:3px;background:#bfc1b7;border-radius:2px;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
        </section>
        <p style="font-size:13px;color:#65675e;margin:0;line-height:1.7;"><span leaf="">{{副标题说明}}</span></p>
      </section>
      <section style="flex-shrink:0;width:112px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:#eeefe9;border:1px dashed #bfc1b7;border-radius:6px;padding:8px;">
        <svg width="72" height="72" viewBox="0 0 64 64" aria-hidden="true" style="display:block;">
          <ellipse cx="32" cy="36" rx="22" ry="18" fill="none" stroke="#4d4f46" stroke-width="2"></ellipse>
          <circle cx="26" cy="30" r="3" fill="#4d4f46"></circle>
          <circle cx="38" cy="30" r="3" fill="#4d4f46"></circle>
          <path d="M28 40 Q32 44 36 40" fill="none" stroke="#4d4f46" stroke-width="1.5"></path>
          <path d="M12 34 L8 28 M52 34 L56 28" stroke="#bfc1b7" stroke-width="2" stroke-linecap="round"></path>
        </svg>
        <span style="font-size:8px;font-weight:700;color:#9ea096;letter-spacing:1px;margin-top:4px;"><span leaf="">DOODLE</span></span>
      </section>
    </section>
  </section>
  <section style="background:#1e1f23;padding:11px 24px;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
    <p style="font-size:12px;color:rgba(255,255,255,0.92);margin:0;font-weight:600;"><span leaf="">{{底部摘要}}</span></p>
    <section style="display:flex;gap:6px;flex-wrap:wrap;">
      <span style="background:#e5e7e0;color:#23251d;padding:3px 8px;border-radius:4px;font-size:8px;font-weight:700;border:1px solid #bfc1b7;"><span leaf="">{{标签1}}</span></span>
      <span style="background:#e5e7e0;color:#23251d;padding:3px 8px;border-radius:4px;font-size:8px;font-weight:700;border:1px solid #bfc1b7;"><span leaf="">{{标签2}}</span></span>
    </section>
  </section>
</section>
```

（`{{旧标题占位}}` 那一行没有真实"旧标题"内容时整行 `<p>` 删除，不留占位删除线空行。）

---

## 组件 3 章节标题 section-title

**用途**：大章节分隔，默认编号形式 01/02/03…，本主题最常用的章节标题。

**可替换字段**：`{{编号}}` `{{标题}}` `{{副标题}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="display:flex;align-items:center;gap:14px;">
      <section style="text-align:center;flex-shrink:0;">
        <p style="margin:0;font-size:24px;font-weight:800;color:#23251d;line-height:1;letter-spacing:-2px;"><span leaf="">{{编号}}</span></p>
        <p style="margin:0;font-size:8px;font-weight:700;color:#9ea096;letter-spacing:2px;"><span leaf="">PART</span></p>
      </section>
      <span style="width:1px;height:36px;background:#bfc1b7;flex-shrink:0;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
      <section>
        <p style="margin:0 0 1px;font-size:17px;font-weight:800;color:#23251d;letter-spacing:0.2px;"><span leaf="">{{标题}}</span></p>
        <p style="margin:0;font-size:11px;font-weight:600;color:#65675e;letter-spacing:1.2px;"><span leaf="">{{副标题}}</span></p>
      </section>
    </section>
  </section>
</section>
```

---

## 组件 10 正文段落 richtext-paragraph

**用途**：普通正文，可内嵌下方"文字强调 a-e"任意子样式。字号/颜色/行高是本主题铁律。

**可替换字段**：`{{正文内容}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="margin:0;font-size:14px;line-height:1.9;text-align:justify;color:#4d4f46;">
      <span leaf="">{{正文内容}}</span>
    </p>
  </section>
</section>
```

### 文字强调（5 种子样式，正文段落内使用，一段不叠加超过 2 种）

**a. 强调加粗** —— 重要术语/产品名

```html
<strong style="color:#23251d;"><span leaf="">{{文字}}</span></strong>
```

**b. 浅底高亮框** —— 关键信息/数据

```html
<span style="background:#eeefe9;padding:1px 5px;border-radius:4px;font-weight:600;color:#23251d;border:1px solid #bfc1b7;"><span leaf="">{{文字}}</span></span>
```

**c. 橙色下划线** —— 重要短语（正文关键词的默认标记，对应 theme-index 权威下划线值）

```html
<span style="border-bottom:2px solid #ed7b2f;font-weight:600;color:#23251d;"><span leaf="">{{文字}}</span></span>
```

**d. 行内代码标签** —— 技术名词/字段名/命令

```html
<span style="background:#eeefe9;color:#23251d;padding:2px 6px;border-radius:4px;font-family:ui-monospace,Menlo,Monaco,Consolas,monospace;font-size:13px;border:1px solid #b6b7af;"><span leaf="">{{代码}}</span></span>
```

**e. 删除线旧词** —— 与"新旧对照段落"（组件 12）配套，单独用时表示"已废弃/被替代的说法"

```html
<span style="color:#9ea096;text-decoration:line-through;"><span leaf="">{{旧文字}}</span></span>
```

---

## 组件 19 图片卡 image-card

**用途**：带说明文字的图片，`<img>` 的 `src` 原样保留用户给的 URL，不改写。

**可替换字段**：`{{图片URL}}` `{{图片说明}}`

```html
<section style="margin-top:24px;">
  <figure style="font-family:'IBM Plex Sans',-apple-system,sans-serif;margin:0;">
    <section style="border-radius:6px;overflow:hidden;border:1px solid #bfc1b7;display:block;">
      <span leaf=""><img src="{{图片URL}}" alt="图片" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span>
    </section>
    <figcaption style="font-size:13px;line-height:1.7;color:#65675e;text-align:center;margin-top:10px;"><span leaf="">{{图片说明}}</span></figcaption>
  </figure>
</section>
```

无说明文字时删掉 `<figcaption>`。

---

## 组件 28 结尾行动区 ending-actions（本主题的签名/CTA 区）

**用途**：文章结尾，点赞·在看·收藏三连区，浅底图标块。

**签名文案适配**：SKILL.md 的作者签名（"我是 {{作者名}}…"两段，默认占位、由用户替换）以正文段落（组件 10）形式放在本组件**之前**；本组件内部 `{{文末互动引导}}` 直接使用 SKILL.md 固定的第二段（"如果你觉得今天这篇有收获…三连，我们下篇见"）。

**可替换字段**：`{{文末互动引导}}`

```html
<section style="margin-top:24px;">
  <section style="background:#fdfdf8;border:1px solid #bfc1b7;border-radius:6px;padding:22px 16px;text-align:center;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="font-size:13px;font-weight:700;color:#23251d;line-height:1.6;margin:0 0 14px;"><span leaf="">{{文末互动引导}}</span></p>
    <section style="display:flex;justify-content:center;gap:18px;margin-bottom:14px;flex-wrap:wrap;">
      <section style="text-align:center;color:#4d4f46;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#eeefe9;border-radius:6px;border:1px solid #bfc1b7;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14 9V5a3 3 0 0 0-3-3l-4 9v11h11.28a2 2 0 0 0 2-1.7l1.38-9a2 2 0 0 0-2-2.3zM7 22H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3"></path></svg>
        </section>
        <span style="font-size:11px;font-weight:600;"><span leaf="">赞</span></span>
      </section>
      <section style="text-align:center;color:#4d4f46;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#eeefe9;border-radius:6px;border:1px solid #bfc1b7;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="3"></circle><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path></svg>
        </section>
        <span style="font-size:11px;font-weight:600;"><span leaf="">在看</span></span>
      </section>
      <section style="text-align:center;color:#23251d;">
        <section style="width:40px;height:40px;display:flex;align-items:center;justify-content:center;margin:0 auto 6px;background:#d4c9b8;border-radius:6px;border:1px solid #b17816;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#23251d" stroke-width="1.8" aria-hidden="true"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
        </section>
        <span style="font-size:11px;font-weight:700;"><span leaf="">收藏</span></span>
      </section>
    </section>
    <p style="line-height:1.6;font-size:10px;color:#9ea096;letter-spacing:2px;margin:0;font-weight:500;"><span leaf="">THANKS FOR READING</span></p>
  </section>
</section>
```

---

## 多行代码块 → 用通用增量库

本主题不设专属多行代码块组件；Markdown 的三反引号围栏代码块直接用 `common-components.md` 的 1a 深色代码块（默认）或 1b 浅色代码块，左竖条/强调色换成本主题墨色 `#1e1f23`；行内代码用本主题"文字强调 d"或组件 11。

---

## 完整文章模板骨架

顺序：全局容器 1 内依次放——

1. 头图卡 2（全文唯一、最前、不设 `margin-top`；其余组件均自带 `margin-top:24px`）
2. 开篇编者按 14（可选，仅原文有独立引言/背景说明时）
3. 章节（组件 3 编号 01、02…递增；章内按需组合 10 正文、11/12 段落变体、13/24 列表、18/19 图片、20 图表、21/22 对比、23 流程、26 案例、15 重点卡、7–9 次级标题）。章节间轻量过渡插 4，强调型分节插 5/6；一篇文章分节样式不超过 2 种交替。
4. 全文收束四选一或组合（按文章类型，见配方表）：31 金句（≤1 处）/ 30 结论+下一步 / 32 一句话摘要 / 34 完整陈述。
5. 常见问题 25（可选）
6. 固定签名段落（组件 10，SKILL.md 固定文案第一段）
7. 作者签名条 33（可选）
8. 结尾行动区 28（`{{文末互动引导}}` 用 SKILL.md 固定文案第二段）

容器闭合**之后**、全文最后一个元素放隐藏标记：

```html
<p style="display:none;">
  <mp-style-type data-value="3"></mp-style-type>
</p>
```

**骨架铁律**：标题类组件权重不同——3 是默认主力，4/6 是轻/中量级分节过渡，5 是重量级强调（≤1–2 处），7/8/9 是章节内二级标题；一篇文章选 2–3 种保持节奏，不要全用一遍。组件 31 是最强收束锚点，只在结尾用一次，不在正文中段重复。

---

## 视觉层级（3 层递进）

| 层级 | 样式 | 用途 | 频率 |
|------|------|------|------|
| **锚点层** | 暗色摘要边框 31、暗色标题条 5、头图卡 2 深色摘要条 | 全文最强收束、专题开篇 | 全文 ≤3 处 |
| **标记层** | 橙色下划线（文字强调 c）、浅底高亮框（文字强调 b） | 正文关键词强调 | 每段 1~3 处 |
| **容器层** | 重点观点卡 15、条目列表卡 24、编者按 14、各类分节条 4/6/9 | 小结、清单、过渡 | 按需 |

---

## 文章类型 → 组件组合配方

按 SKILL.md 第 3 步判定的文章类型选配方；核心组件构成本篇的排版主旋律，点缀组件按内容出现处使用，一篇文章点缀组件种类 ≤3。

| 文章类型 | 核心组件组合 | 点缀组件 |
|---|---|---|
| 教程/操作指南 | 头图卡2 + 章节标题3 + 步骤内联标题7 + 正文段落10 + 行内代码段落11 + 无序列表13 | 流程示意图23、常见问题列表25、图片卡19 |
| 盘点/工具清单 | 头图卡2 + 章节标题3 + 条目列表卡24 + 对比摘要卡21/精简对照表22 + 图片卡19 | 路线胶囊组29、信任墙27 |
| 观点/深度分析 | 头图卡2 + 章节标题3 + 强调标题8 + 正文段落10 + 重点观点卡15 + 暗色摘要边框31 | 编者按14、新旧对照段落12 |
| 数据复盘/报告 | 头图卡2 + 期号徽章条6 + 前导词标题9 + 图表占位卡20 + 精简对照表22 + 暗色摘要分栏30 | 流程示意图23、行内代码段落11（指标术语） |
| 访谈/人物特稿 | 头图卡2 + 章节标题3 + 编者按14 + 正文段落10 + 案例时间线26 + 作者签名条33 | 新旧对照段落12（观点前后变化）、暗色摘要边框31（引语收束） |
| 生活/情感随笔 | 头图卡2 + 内刊标签条4 + 正文段落10 + 分割点17 + 重点观点卡15 | 摘要横幅条32 |
| 案例实战 | 头图卡2 + 章节标题3 + 案例时间线26 + 对比摘要卡21 + 结尾内容块34 | 信任墙27、重点观点卡15 |

所有类型共用固定结构：头图卡2 + 固定签名段落(组件10) + 结尾行动区28 + 隐藏标记。

---

## Markdown → 橄榄手记 映射规则

| Markdown 元素 | 对应组件 | 说明 |
|---|---|---|
| `# 标题` | 头图卡2 主标题/强调词 | 平台标题另设，头图卡标题从中提炼 |
| 文章开头 `> 引言` | 组件14 编者按 或并入头图卡"底部摘要" | 视引言长度而定 |
| `## 章节标题` | 组件3 section-title（默认）/ 组件6 期号徽章条（专题式，可选变体） | 编号 01/02/03… |
| `### 子标题` | 组件7 步骤内联标题（教程步骤）/ 组件9 前导词标题（系列分节）/ 组件8 强调标题（观点强调） | 按语境三选一 |
| 普通段落 | 组件10 正文段落 | 每段主动标 1~3 处橙色下划线（文字强调 c） |
| `**加粗文字**` | 文字强调 a 强调加粗 | |
| `==高亮文字==` | 文字强调 b 浅底高亮框 | |
| `<u>下划线</u>` / `++文字++` | 文字强调 c 橙色下划线 | 次要强调（默认标记） |
| `~~删除文字~~` | 文字强调 e 删除线旧词 | 常与新表述搭配用组件12 |
| 行内 `` `code` `` / 技术名词/字段名 | 文字强调 d 行内代码标签 | 整句强调用组件11 |
| ` ``` 多行代码块 ``` ` | 通用库1a深色/1b浅色 | 左竖条换本主题墨色 `#1e1f23` |
| 无序/有序列表 | 组件13 无序列表（简单）/ 组件24 条目列表卡（需标题+说明两层） | |
| 表格 | 组件22 精简对照表（≥2列数据对照）/ 组件21 对比摘要卡（二元对比） | 不用 `table`/`grid`，flex 仿表格 |
| `![说明](图片)` | 组件19 图片卡 | 有说明才加 `<figcaption>` |
| `![](图片)` 无说明/通栏 | 组件18 通栏图片 | |
| `---` 分割线 | 组件16 分割线（正式）/ 组件17 分割点（轻松） | |
| `> 引用`（非开头） | 组件14 编者按 / 组件15 重点观点卡 | 视语气选择 |
| 案例/示例展开 | 组件26 案例时间线 | |
| 常见问题 | 组件25 常见问题列表 | |
| 文末总结/结语 | 组件34 结尾内容块 / 组件31 暗色摘要边框 / 组件30 暗色摘要分栏 / 组件32 摘要横幅条 | 四选一，按篇幅和语气选 |
| 文末 | 组件28 ending-actions（+ 固定签名段落） | 固定签名段落放 ending-actions 前 |

---

## Detail Files

- `references/theme-olive-journal-headings.md` — 组件 4–9（内刊标签条、暗色标题条、期号徽章条、步骤内联标题、强调标题、前导词标题）的完整 HTML；选定其中某个分节/二级标题时用 `muse.read` 打开。
- `references/theme-olive-journal-body.md` — 组件 11–18、20、24、25（行内代码段落、新旧对照、无序列表、编者按、重点观点卡、分割线/点、通栏图片、图表占位卡、条目列表卡、FAQ）的完整 HTML；正文需要这些变体时打开。
- `references/theme-olive-journal-data-cases.md` — 组件 21–23、26、27、29（对比摘要卡、精简对照表、SVG 流程示意图、案例时间线、信任墙、路线胶囊组）的完整 HTML；出现对比/数据/流程/案例时打开。
- `references/theme-olive-journal-closing.md` — 组件 30–34（暗色摘要分栏、暗色摘要边框、摘要横幅条、作者签名条、结尾内容块）的完整 HTML；选定收束形式时打开。
