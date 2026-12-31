#!/usr/bin/env python3
# 骨架：数据仪表盘。一份数据报告——报告头→KPI大数字带→图表卡逐节（先图后解读）
#   →对比表（斑马纹）→结论框（深底白字三条）→方法与来源→投票式互动。
# 输入 article dict：title/subtitle/date/intro/highlights/sections[{heading,paras,image,caption}]
#   /quote/ending/question，可选 dashboard={asof,sample,kpis[(数值,标签,注)],table{title,head,rows},conclusions[三条],source}
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
MONO = "font-family:'SF Mono',Consolas,'Courier New',monospace;"
INK, GRAY, BLUE, LINE = "#1f2937", "#6b7280", "#1d4ed8", "#dbe3f0"
BOLD = f"color:{BLUE};font-weight:700;"
GREEN, RED = "#059669", "#dc2626"

def _kpi_band(kpis):
    cells = ""
    for value, label, note in kpis:
        cells += (f'<td style="width:{100//len(kpis)}%;text-align:center;padding:14px 4px;'
                  f'border:1px solid {LINE};background:#f5f8ff;">'
                  f'<p style="{SANS}font-size:26px;font-weight:900;color:{BLUE};margin:0;line-height:1.2;">' + L(value) + "</p>"
                  f'<p style="{SANS}font-size:12px;color:{GRAY};margin:4px 0 0;">' + L(label) + "</p>"
                  + (f'<p style="{SANS}font-size:11px;color:{GRAY};margin:2px 0 0;">' + L(note) + "</p>" if note else "")
                  + "</td>")
    return f'<table style="width:100%;border-collapse:collapse;margin:0 0 18px;"><tr>{cells}</tr></table>'

def _table(t):
    head = "".join(f'<th style="{SANS}font-size:13px;font-weight:700;color:#ffffff;background:{BLUE};'
                   f'padding:8px 10px;text-align:left;">' + L(h) + "</th>" for h in t["head"])
    rows = ""
    for i, row in enumerate(t["rows"]):
        bg = "#f5f8ff" if i % 2 == 0 else "#ffffff"
        rows += "<tr>" + "".join(
            f'<td style="{SANS}font-size:13px;color:{INK};padding:8px 10px;background:{bg};'
            f'border-bottom:1px solid {LINE};">' + rich(c, BOLD) + "</td>" for c in row) + "</tr>"
    title = (f'<p style="{SANS}font-size:14px;font-weight:800;color:{INK};margin:0 0 8px;">'
             + L(t["title"]) + "</p>") if t.get("title") else ""
    return (title + f'<table style="width:100%;border-collapse:collapse;margin:0 0 18px;">'
            f"<tr>{head}</tr>{rows}</table>")

def render(a):
    d = a.get("dashboard", {})
    H = ['<section style="background:#ffffff;padding:28px 22px 26px;">']
    # 报告头
    H.append(f'<p style="{MONO}font-size:12px;color:{BLUE};margin:0 0 10px;letter-spacing:.2em;">'
             + L("你的公众号 · 数据报告") + "</p>")
    H.append(f'<p style="{SANS}font-size:23px;line-height:1.45;font-weight:900;color:{INK};margin:0 0 10px;">'
             + L(a["title"]) + "</p>")
    meta = "　".join(x for x in [d.get("asof", ""), d.get("sample", "")] if x)
    if meta:
        H.append(f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0 0 16px;padding-bottom:12px;'
                 f'border-bottom:2px solid {BLUE};">' + L(meta) + "</p>")
    # KPI 带
    if d.get("kpis"):
        H.append(_kpi_band(d["kpis"]))
    # KPI 图卡（可选）
    if a.get("hero_image"):
        H.append(figure(a["hero_image"], a.get("hero_caption"),
                        img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};",
                        caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                        caption_prefix="图：", wrapper_style="margin:14px 0;"))
    # 导语
    H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a["intro"], BOLD) + "</p>")
    # 效果速览 = 指标解读
    if a.get("highlights"):
        H.append(f'<section style="border:1px solid {LINE};background:#f9fbff;padding:14px 16px;margin:0 0 20px;">'
                 f'<p style="{SANS}font-size:13px;font-weight:800;color:{BLUE};margin:0 0 10px;letter-spacing:.15em;">'
                 + L("效果速览") + "</p>")
        for h in a["highlights"]:
            H.append(f'<p style="{SANS}font-size:14px;line-height:1.8;color:{INK};margin:0 0 8px;">'
                     + L("▸ ", f"color:{BLUE};font-weight:700;") + rich(h, BOLD) + "</p>")
        H.append("</section>")
    # 小节：先图后解读
    for s in a["sections"]:
        H.append(f'<p style="{SANS}font-size:17px;font-weight:800;color:{INK};margin:22px 0 12px;'
                 f'border-left:4px solid {BLUE};padding-left:10px;">' + L(s["heading"]) + "</p>")
        if s.get("image"):
            H.append(figure(s["image"], s.get("caption"),
                            img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};",
                            caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                            caption_prefix="图：", wrapper_style="margin:14px 0 12px;"))
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + rich(para, BOLD) + "</p>")
    # 对比表
    if d.get("table"):
        H.append(_table(d["table"]))
    # 金句
    if a.get("quote"):
        H.append(f'<section style="border-left:4px solid {BLUE};background:#f5f8ff;padding:14px 16px;margin:0 0 20px;">'
                 f'<p style="{SANS}font-size:16px;line-height:1.8;font-weight:700;color:{INK};margin:0;">'
                 + L(a["quote"]) + "</p></section>")
    # 结论框
    if d.get("conclusions"):
        H.append(f'<section style="background:#16233f;padding:18px 18px 8px;margin:0 0 20px;">'
                 f'<p style="{SANS}font-size:13px;font-weight:800;color:#93c5fd;margin:0 0 12px;letter-spacing:.2em;">'
                 + L("结论") + "</p>")
        for c in d["conclusions"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.8;color:#ffffff;margin:0 0 10px;">'
                     + L("· ", "color:#93c5fd;font-weight:700;")
                     + rich(c, "color:#fbbf24;font-weight:700;") + "</p>")
        H.append("</section>")
    # 结尾 + 投票互动
    H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 12px;">'
             + rich(a.get("ending", ""), BOLD) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 18px;">'
                 + rich(a["question"], BOLD) + "</p>")
    # 方法与来源 + 页脚
    if d.get("source"):
        H.append(f'<p style="{SANS}font-size:12px;line-height:1.7;color:{GRAY};margin:0 0 14px;'
                 f'border-top:1px solid {LINE};padding-top:12px;">' + L("方法与来源：" + d["source"]) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;color:{GRAY};margin:0;text-align:center;line-height:2;">'
             + L("关注「你的公众号」，每天一份补给") + "</p>")
    H.append("</section>")
    return "\n".join(H)

if __name__ == "__main__":
    import json
    print(render(json.load(open(sys.argv[1]))))
