# 橄榄手记 · 标题类组件（4–9）

组件 3 之外的分节/二级标题。选定要用其中某个时打开本文件取其完整 HTML；选哪种、频率上限见主文件「组件索引」与骨架铁律。

设计变量、WeChat 兼容铁律与组件选择规则见 `theme-olive-journal.md`。以下组件均为内联样式，可直接复制粘贴到微信公众号编辑器。

---

## 组件 4 内刊标签条 masthead-minimal-label

**用途**：轻量分节条，比章节标题更轻，适合章节之间的期号/存档标记，或不需要大标题的小节过渡。

**可替换字段**：`{{刊头标签}}` `{{版本号}}` `{{存档说明}}`

```html
<section style="margin-top:24px;">
  <section style="background:#eeefe9;border:1px solid #bfc1b7;border-radius:6px;padding:12px 16px;font-family:'IBM Plex Sans',-apple-system,sans-serif;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;">
    <p style="margin:0;font-size:10px;font-weight:800;letter-spacing:4px;color:#23251d;"><span leaf="">{{刊头标签}}</span></p>
    <section style="display:flex;gap:8px;flex-wrap:wrap;">
      <span style="font-size:10px;color:#65675e;font-weight:700;"><span leaf="">{{版本号}}</span></span>
      <span style="font-size:10px;color:#9ea096;"><span leaf="">{{存档说明}}</span></span>
    </section>
  </section>
</section>
```

---

## 组件 5 暗色标题条 masthead-black-strip

**用途**：强调型分节条，深色底，适合专题/特辑开篇，比组件 4 更重、更醒目，一篇文章慎用（≤1-2 处）。

**可替换字段**：`{{刊头标签}}` `{{说明文字}}`

```html
<section style="margin-top:24px;">
  <section style="background:#1e1f23;border:1px solid #23251d;border-radius:6px;overflow:hidden;font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="padding:12px 16px;display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;">
      <p style="margin:0;font-size:10px;font-weight:800;letter-spacing:4px;color:#ffffff;"><span leaf="">{{刊头标签}}</span></p>
      <p style="margin:0;font-size:10px;color:rgba(255,255,255,0.68);"><span leaf="">{{说明文字}}</span></p>
    </section>
  </section>
</section>
```

---

## 组件 6 期号徽章条 masthead-issue-badge

**用途**：圆形编号徽章 + 说明，适合子章节或专题起始，比组件 3 章节标题更紧凑、更像"期刊卷号"。

**可替换字段**：`{{期号}}` `{{标题}}` `{{说明}}` `{{卷标}}`

```html
<section style="margin-top:24px;">
  <section style="background:#fdfdf8;border:1px solid #bfc1b7;border-radius:6px;padding:14px 16px;font-family:'IBM Plex Sans',-apple-system,sans-serif;display:flex;align-items:center;justify-content:space-between;gap:10px;">
    <section style="display:flex;align-items:center;gap:10px;">
      <span style="display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:50%;background:#1e1f23;color:#fff;font-size:11px;font-weight:800;"><span leaf="">{{期号}}</span></span>
      <section>
        <p style="margin:0 0 3px;font-size:11px;font-weight:800;color:#23251d;letter-spacing:1px;"><span leaf="">{{标题}}</span></p>
        <p style="margin:0;font-size:11px;color:#65675e;"><span leaf="">{{说明}}</span></p>
      </section>
    </section>
    <span style="font-size:10px;color:#9ea096;"><span leaf="">{{卷标}}</span></span>
  </section>
</section>
```

---

## 组件 7 步骤内联标题 step-heading-inline

**用途**：教程类文章的步骤小标题，"Step N" 药丸标签 + 标题文字，一行紧凑呈现。

**可替换字段**：`{{步骤序号}}` `{{步骤标题}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="display:flex;align-items:center;gap:10px;">
      <span style="background:#1e1f23;color:#fff;padding:4px 10px;border-radius:4px;font-size:11px;font-weight:700;"><span leaf="">{{步骤序号}}</span></span>
      <span style="font-size:14px;font-weight:600;color:#4d4f46;"><span leaf="">{{步骤标题}}</span></span>
    </section>
  </section>
</section>
```

---

## 组件 8 强调标题 highlight-title

**用途**：三级标题，底纹强调（荧光笔式内阴影），比组件 7/9 更强调"标题本身值得注意"，适合观点类文章的核心论点小标题。

**可替换字段**：`{{标题文字}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <h3 style="font-size:18px;font-weight:700;color:#23251d;margin:0;padding:0 2px;display:block;width:fit-content;box-shadow:inset 0 -0.5em 0 rgba(245,78,0,0.18);"><span leaf="">{{标题文字}}</span></h3>
  </section>
</section>
```

---

## 组件 9 前导词标题 kicker-title

**用途**：带前导词（Kicker）+ 进度指示的标题，适合系列文章的分节，右侧可标"当前/总数"。

**可替换字段**：`{{Kicker标签}}` `{{标题}}` `{{进度}}`

```html
<section style="margin-top:24px;">
  <section style="font-family:'IBM Plex Sans',-apple-system,sans-serif;">
    <section style="display:flex;align-items:flex-end;gap:12px;flex-wrap:wrap;border-bottom:1px solid #bfc1b7;padding-bottom:10px;">
      <span style="font-size:10px;font-weight:800;letter-spacing:3px;color:#ed7b2f;text-transform:uppercase;"><span leaf="">{{Kicker标签}}</span></span>
      <span style="font-size:18px;font-weight:800;color:#23251d;line-height:1.2;"><span leaf="">{{标题}}</span></span>
      <span style="margin-left:auto;font-size:10px;color:#9ea096;font-variant-numeric:tabular-nums;"><span leaf="">{{进度}}</span></span>
    </section>
  </section>
</section>
```

