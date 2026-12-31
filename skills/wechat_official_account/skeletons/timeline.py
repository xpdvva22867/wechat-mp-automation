#!/usr/bin/env python3
# 骨架：时间线编年。起点锚→竖线圆点节点逐节推进（转折点放大）→里程碑牌金句→终点锚。
# sections 每节需 stage 字段（时间/阶段标签），可选 turning=True 标转折点。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
MONO = "font-family:'SF Mono',Consolas,'Courier New',monospace;"
NAVY, AMBER, INK, GRAY, LINE = "#1e3a5f", "#d97706", "#1f2937", "#6b7280", "#cbd5e1"
BOLD = f"color:{NAVY};font-weight:700;"

def node(stage, heading, turning=False):
    dot = (f'<section style="flex:none;width:15px;height:15px;border-radius:50%;margin-top:5px;'
           f'background:{AMBER if turning else "#ffffff"};border:3px solid {AMBER if turning else NAVY};"></section>')
    return (f'<section style="display:flex;margin:30px 0 10px;">' + dot
            + f'<section style="margin-left:14px;">'
            f'<p style="{MONO}font-size:13px;font-weight:700;color:{AMBER if turning else NAVY};margin:0;letter-spacing:.08em;">'
            + L(stage + ("　·　转折点" if turning else "")) + "</p>"
            f'<p style="{SANS}font-size:18px;line-height:1.5;font-weight:800;color:{INK};margin:3px 0 0;">'
            + L(heading) + "</p></section></section>")

def body(html, extra=""):
    return (f'<section style="border-left:2px solid {LINE};margin-left:9px;padding:2px 0 4px 26px;">'
            f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 12px;{extra}">{html}</p></section>')

def render(a):
    H = ['<section style="background:#ffffff;padding:28px 20px 24px;">']
    H.append(f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0 0 10px;letter-spacing:.3em;">'
             + L("你的公众号　·　编年") + "</p>"
             f'<p style="{SANS}font-size:23px;line-height:1.45;font-weight:900;color:{INK};margin:0 0 12px;">'
             + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:14px;line-height:1.75;color:{GRAY};margin:0 0 8px;">'
                 + L(a["subtitle"]) + "</p>")
    # 起点锚
    H.append(node(a.get("date", "起点"), "事情是这样开始的"))
    H.append(body(rich(a["intro"], BOLD)))
    if a.get("highlights"):
        for h in a["highlights"]:
            H.append(body(L("—　", f"color:{AMBER};font-weight:700;") + rich(h, BOLD)))
    for s in a["sections"]:
        H.append(node(s.get("stage", ""), s["heading"], s.get("turning", False)))
        for para in s["paras"]:
            H.append(body(rich(para, BOLD)))
        if s.get("image"):
            cap = (s.get("stage", "") + "　" + s["caption"]) if s.get("caption") else None
            H.append(f'<section style="border-left:2px solid {LINE};margin-left:9px;padding:2px 0 4px 26px;">'
                     + figure(s["image"], cap,
                              caption_style=f"{SANS}font-size:13px;color:{GRAY};text-align:left;",
                              wrapper_style="margin:10px 0 12px;")
                     + "</section>")
    # 里程碑牌（金句）
    if a.get("quote"):
        H.append(f'<section style="background:{NAVY};border-radius:10px;padding:20px 22px;margin:32px 0 6px;text-align:center;">'
                 f'<p style="{SANS}font-size:12px;color:#93c5fd;margin:0 0 8px;letter-spacing:.3em;">' + L("里程碑") + "</p>"
                 f'<p style="{SANS}font-size:18px;line-height:1.7;font-weight:800;color:#ffffff;margin:0;">'
                 + L(a["quote"]) + "</p></section>")
    # 终点锚
    H.append(node("现在", "接下来看什么"))
    tail = a.get("ending", "")
    if a.get("question"):
        tail += a["question"]
    H.append(body(rich(tail, BOLD)))
    H.append(f'<p style="{SANS}font-size:12px;color:{GRAY};margin:26px 0 0;text-align:center;letter-spacing:.2em;">'
             + L("—　你的公众号　—") + "</p></section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_timeline.html")
    open(out, "w", encoding="utf-8").write(render(ARTICLE))
    print(out)
