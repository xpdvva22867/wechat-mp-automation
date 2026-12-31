# 橄榄手记 · 正文与媒体组件（11–18、20、24、25）

正文变体、列表、卡片、分割线与图片/图表占位。选定要用其中某个时打开本文件取其完整 HTML；核心正文（组件 10）与图片卡（19）在主文件。

设计变量、WeChat 兼容铁律与组件选择规则见 `theme-olive-journal.md`。以下组件均为内联样式，可直接复制粘贴到微信公众号编辑器。

---

## 组件 11 行内代码段落 inline-code-paragraph

**用途**：正文中需要突出一小段代码/命令/字段名的整句表达（比文字强调 d 更完整的一句话场景）。

**可替换字段**：`{{正文前半}}` `{{代码}}` `{{正文后半}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="margin:0;font-size:14px;color:#4d4f46;line-height:1.9;">
      <span leaf="">{{正文前半}}&nbsp;</span><span style="background:#eeefe9;color:#23251d;padding:2px 6px;border-radius:4px;font-family:ui-monospace,Menlo,Monaco,Consolas,monospace;font-size:13px;border:1px solid #b6b7af;"><span leaf="">{{代码}}</span></span><span leaf="">&nbsp;{{正文后半}}</span>
    </p>
  </section>
</section>
```

---

## 组件 12 新旧对照段落 before-after-paragraph

**用途**：术语变更、观点修正、版本对比等"从 A 到 B"的一句话表达。

**可替换字段**：`{{旧表述}}` `{{新表述}}` `{{差异点}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="margin:0;font-size:14px;line-height:1.9;text-align:justify;color:#4d4f46;">
      <span style="font-size:14px;color:#9ea096;letter-spacing:0.3px;text-decoration:line-through;"><span leaf="">{{旧表述}}</span></span>
      <span style="margin-left:6px;font-weight:700;color:#23251d;"><span leaf="">{{新表述}}</span></span>
      <span style="margin-left:6px;background:#e5e7e0;padding:1px 5px;border-radius:4px;font-weight:600;color:#23251d;border:1px solid #bfc1b7;"><span leaf="">{{差异点}}</span></span>
    </p>
  </section>
</section>
```

---

## 组件 13 无序列表 bullet-list-basic

**用途**：简单并列条目，不需要标题+说明两层结构时用它（需要两层结构用组件 24）。

**可替换字段**：`{{列表项}}`（可重复 N 次）

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <ul style="margin:0;padding-left:22px;line-height:1.8;list-style-position:outside;">
      <li style="margin-bottom:8px;font-size:15px;color:#4d4f46;list-style-type:disc;">
        <section><span leaf="">{{列表项}}</span></section>
      </li>
    </ul>
  </section>
</section>
```

---

## 组件 14 编者按 editors-note

**用途**：深色标题条 + 浅底正文，用于章节前的提醒/背景说明，也可用作文章开头的引言卡。

**可替换字段**：`{{批注标签}}`（如 `EDITOR'S NOTE`）`{{批注小字}}` `{{编者按正文}}`

```html
<section style="margin-top:24px;">
  <section style="background:#fdfdf8;border:1px solid #bfc1b7;border-radius:6px;overflow:hidden;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="padding:10px 16px;background:#1e1f23;display:flex;align-items:center;justify-content:space-between;gap:10px;">
      <p style="margin:0;font-size:10px;font-weight:800;letter-spacing:2px;color:#ffffff;"><span leaf="">{{批注标签}}</span></p>
      <span style="font-size:10px;color:rgba(255,255,255,0.65);"><span leaf="">{{批注小字}}</span></span>
    </section>
    <section style="padding:16px 18px 18px;background:#eeefe9;">
      <p style="margin:0;font-size:14px;line-height:1.9;color:#4d4f46;text-align:justify;"><span leaf="">{{编者按正文}}</span></p>
    </section>
  </section>
</section>
```

---

## 组件 15 重点观点卡 key-point-card

**用途**：段落级重点强调，比正文强调更完整——独立成一张卡片，内部用橙色下划线扣题。

**可替换字段**：`{{重点观点}}` `{{补充说明}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="background:#fdfdf8;border-radius:6px;padding:16px 18px;border:1px solid #bfc1b7;">
      <p style="font-size:14px;color:#4d4f46;margin:0;line-height:1.8;text-align:justify;">
        <strong style="color:#23251d;border-bottom:3px solid #ed7b2f;"><span leaf="">{{重点观点}}</span></strong><span leaf="">&nbsp;{{补充说明}}</span>
      </p>
    </section>
  </section>
</section>
```

---

## 组件 16 分割线 divider-solid

**用途**：简单实线分割，章节内部小段落之间的轻量切分。

```html
<section style="margin-top:24px;">
  <hr style="border:none;height:2px;background:#bfc1b7;margin:0;">
</section>
```

---

## 组件 17 分割点 divider-dots

**用途**：三色点缀分隔符，比实线更轻、更有设计感，适合情绪/生活类内容的段落间隔。

```html
<section style="margin-top:24px;">
  <section style="display:flex;align-items:center;justify-content:center;gap:10px;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <span style="width:8px;height:8px;border-radius:50%;background:#4d4f46;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
    <span style="width:8px;height:8px;border-radius:50%;background:#bfc1b7;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
    <span style="width:8px;height:8px;border-radius:50%;background:#ed7b2f;display:inline-block;overflow:hidden;vertical-align:middle;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span>
  </section>
</section>
```

---

## 组件 18 通栏图片 media-full-bleed-image

**用途**：无说明文字的通栏大图，边到边出血效果（负边距抵消容器 8px 内边距，让图片视觉上顶到最边缘）。

**可替换字段**：`{{图片URL}}`

```html
<section style="margin-top:24px;">
  <section style="padding:0 8px;margin:0 -8px;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="background:#fdfdf8;border-radius:6px;padding:6px;border:1px solid #bfc1b7;">
      <figure style="margin:0;border-radius:4px;overflow:hidden;">
        <span leaf=""><img src="{{图片URL}}" alt="通栏图片" style="max-width:100%;height:auto;display:block;margin:0 auto;"></span>
      </figure>
    </section>
  </section>
</section>
```

---

## 组件 20 图表占位卡 chart-card

**用途**：图表/可视化的占位展示区，标签+占位框。有真实图表图片时，把占位框内容换成组件 19 的图片写法。

**可替换字段**：`{{图表标签}}`（如 `CHART`）`{{占位说明}}`

```html
<section style="margin-top:24px;">
  <section style="padding:18px;border-radius:6px;background:#fdfdf8;border:1px solid #bfc1b7;text-align:center;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="margin:0 0 12px;font-size:12px;color:#65675e;font-weight:700;letter-spacing:1px;"><span leaf="">{{图表标签}}</span></p>
    <section style="min-height:140px;border-radius:6px;background:#eeefe9;display:flex;align-items:center;justify-content:center;border:1px dashed #bfc1b7;">
      <span style="font-size:14px;color:#4d4f46;"><span leaf="">{{占位说明}}</span></span>
    </section>
  </section>
</section>
```

---

## 组件 24 条目列表卡 item-list-card

**用途**：标题+说明两层结构的并列条目（比组件 13 无序列表信息量更大），胶囊标题 + 圆点色标 + 说明段落，可重复 N 次。

**可替换字段**：`{{条目标题}}` `{{条目说明}}`；圆点颜色可在 `#ed7b2f`（强调）/`#4d4f46`（常规）间轮换区分条目类型

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="margin-bottom:14px;">
      <p style="margin:0 0 6px;">
        <span style="display:inline-block;font-size:13px;font-weight:700;color:#23251d;background:#e5e7e0;padding:3px 10px;border-radius:999px;border:1px solid #bfc1b7;">
          <span style="display:inline-block;width:6px;height:6px;background:#ed7b2f;border-radius:50%;margin-right:5px;vertical-align:middle;overflow:hidden;font-size:0;line-height:0;"><span leaf="">&nbsp;</span></span><span leaf="">&nbsp;{{条目标题}}&nbsp;</span>
        </span>
      </p>
      <p style="font-size:13px;color:#4d4f46;margin:0;line-height:1.7;text-align:justify;"><span leaf="">{{条目说明}}</span></p>
    </section>
  </section>
</section>
```

---

## 组件 25 常见问题列表 faq-listing

**用途**：结尾或章节内的 FAQ 清单，编号+问题一行式，简洁不展开答案（答案另起正文段落）。

**可替换字段**：`{{FAQ标签}}`（如 `COMMON QUESTIONS`）`{{问题}}`（可重复 N 次）

```html
<section style="margin-top:24px;">
  <section style="background:#fdfdf8;border:1px solid #bfc1b7;padding:18px;box-sizing:border-box;border-radius:6px;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <p style="margin:0 0 12px;font-size:10px;line-height:1.6;color:#9ea096;letter-spacing:3px;font-weight:800;"><span leaf="">{{FAQ标签}}</span></p>
    <section style="padding:10px 0;border-top:1px solid #bfc1b7;">
      <p style="margin:0;font-size:15px;line-height:1.8;color:#23251d;font-weight:800;"><span leaf="">01 / {{问题}}</span></p>
    </section>
    <section style="padding:10px 0;border-top:1px solid #bfc1b7;border-bottom:1px solid #bfc1b7;">
      <p style="margin:0;font-size:15px;line-height:1.8;color:#23251d;font-weight:800;"><span leaf="">02 / {{问题}}</span></p>
    </section>
  </section>
</section>
```

（问题多于 2 条时，中间条目只加 `border-top`，最后一条同时加 `border-top` + `border-bottom` 收尾。）

