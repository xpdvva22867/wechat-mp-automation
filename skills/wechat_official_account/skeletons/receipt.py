#!/usr/bin/env python3
# 骨架：票据账单。一张小票——票头→明细行→小计/优惠/实付→条码→找零金句→票尾。
# 输入 article dict：title/subtitle/date/issue/intro/highlights/sections[{heading,paras,image,caption}]
#   /quote/ending/question，可选 receipt={no,items[(项目,数值)],subtotal,discount,total,change}
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

MONO = "font-family:'SF Mono',Consolas,'Courier New',monospace;"
SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, GRAY, RED, PAPER = "#222222", "#8a8578", "#dc2626", "#fffdf5"
BOLD = f"color:{INK};font-weight:700;background:#fde68a;padding:0 2px;"
DASH = f"border-top:2px dashed #c9c2ae;margin:18px 0;"

def _row(name, value, size=14, weight=400, color=INK):
    return (f'<table style="width:100%;border-collapse:collapse;margin:0 0 8px;"><tr>'
            f'<td style="{MONO}font-size:{size}px;font-weight:{weight};color:{color};white-space:nowrap;">{L(name)}</td>'
            f'<td style="border-bottom:2px dotted #c9c2ae;width:99%;"></td>'
            f'<td style="{MONO}font-size:{size}px;font-weight:{weight};color:{color};white-space:nowrap;text-align:right;">{L(value)}</td>'
            f'</tr></table>')

def _barcode():
    widths = [3,1,2,1,1,3,2,2,1,1,3,1,2,1,3,3,1,2,1,1,2,3,1,1,2,1,3,2,1,2]
    bars = "".join(f'<span leaf="" style="display:inline-block;width:{w}px;height:44px;background:{INK};margin-right:2px;"></span>' for w in widths)
    return f'<p style="text-align:center;margin:20px 0 4px;">{bars}</p>'

def render(a):
    r = a.get("receipt", {})
    H = [f'<section style="background:{PAPER};padding:30px 24px 26px;">']
    # 票头
    H.append(f'<p style="{MONO}font-size:20px;font-weight:800;color:{INK};margin:0;text-align:center;letter-spacing:.3em;">' + L("你的公众号") + "</p>"
             f'<p style="{MONO}font-size:12px;color:{GRAY};margin:6px 0 0;text-align:center;">'
             + L(f"单号 {r.get('no','NO.20261227')}　{a.get('date','')}　{a.get('issue','')}") + "</p>"
             f'<p style="{DASH}"></p>')
    # 标题当商品名大字
    H.append(f'<p style="{SANS}font-size:23px;line-height:1.5;font-weight:900;color:{INK};margin:0 0 8px;text-align:center;">' + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:14px;line-height:1.7;color:{GRAY};margin:0 0 4px;text-align:center;">' + L(a["subtitle"]) + "</p>")
    H.append(f'<p style="{DASH}"></p>')
    # 导语
    H.append(f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 14px;">' + rich(a["intro"], BOLD) + "</p>")
    # 明细行：效果速览做成账目明细
    if a.get("highlights"):
        H.append(f'<p style="{MONO}font-size:13px;color:{GRAY};margin:0 0 10px;letter-spacing:.25em;">' + L("— 明细 ITEMS —") + "</p>")
        for h in a["highlights"]:
            H.append(f'<p style="{SANS}font-size:14px;line-height:1.8;color:{INK};margin:0 0 8px;">' + L("· ", f"color:{RED};font-weight:700;") + rich(h, BOLD) + "</p>")
    # 账目行（价格类）
    for name, value in r.get("items", []):
        H.append(_row(name, value))
    # 小节：分组行 + 正文 + 票据附件图
    for s in a["sections"]:
        H.append(f'<p style="{DASH}"></p>')
        H.append(f'<p style="{SANS}font-size:17px;font-weight:800;color:{INK};margin:0 0 12px;">'
                 + L("▸ ", f"color:{RED};") + L(s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 14px;">' + rich(para, BOLD) + "</p>")
        if s.get("image"):
            H.append(figure(s["image"], s.get("caption"),
                            img_style="max-width:100%;height:auto;display:block;margin:0 auto;border:2px dashed #c9c2ae;",
                            caption_style=f"{MONO}font-size:12px;color:{GRAY};text-align:center;",
                            caption_prefix="附件：", wrapper_style="margin:14px 0;"))
    # 小计/优惠/实付
    if r.get("total"):
        H.append(f'<p style="{DASH}"></p>')
        if r.get("subtotal"): H.append(_row("小计", r["subtotal"]))
        if r.get("discount"): H.append(_row("优惠", r["discount"], color=RED))
        H.append(_row("实付", r["total"], size=20, weight=900))
    # 条码 + 找零金句
    H.append(_barcode())
    H.append(f'<p style="{MONO}font-size:11px;color:{GRAY};margin:0 0 18px;text-align:center;letter-spacing:.4em;">' + L(r.get("no", "NO.20261227")) + "</p>")
    if a.get("quote"):
        H.append(f'<section style="border:2px solid {RED};padding:14px 16px;margin:0 0 18px;text-align:center;">'
                 f'<p style="{MONO}font-size:12px;color:{RED};margin:0 0 6px;letter-spacing:.3em;">' + L("找零 · 一句话") + "</p>"
                 f'<p style="{SANS}font-size:16px;line-height:1.8;font-weight:700;color:{INK};margin:0;">' + L(a["quote"]) + "</p></section>")
    # 票尾
    H.append(f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 12px;">' + rich(a.get("ending", ""), BOLD) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 16px;">' + rich(a["question"], BOLD) + "</p>")
    H.append(f'<p style="{DASH}"></p>'
             f'<p style="{MONO}font-size:13px;color:{GRAY};margin:0;text-align:center;line-height:2;">'
             + L("谢谢惠顾 · 欢迎再来") + "<br/>" + L("关注「你的公众号」　已核实 ✓") + "</p>")
    H.append("</section>")
    return "\n".join(H)

if __name__ == "__main__":
    import json
    print(render(json.load(open(sys.argv[1]))))
