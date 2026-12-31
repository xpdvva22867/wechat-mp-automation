# 骨架：家庭专线网图（2026-12-29 按主题开发，Tailscale篇首用）
# 整篇是一张私人组网图：节点连线牌头 → 痛点开场 → 接入清单（效果速览）
# → 节点逐节 → 专线金句 → 加入网络互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#eef4f6"
INK = "#12303a"
DEEP = "#0d2b3a"
TEAL = "#0e9f8a"
AMBER = "#f2a93b"
MUT = "#6d8a94"
BOLD = "color:#0b7a68;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#2c424c;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def node_row():
    cells = ""
    for sym, bg in [("⌂", TEAL), ("—●—", AMBER), ("▣", "#3f8fd2"), ("—●—", AMBER), ("✈", TEAL)]:
        cells += (f'<span leaf="" style="display:inline-block;margin:0 5px;'
                  f'font-size:22px;color:{bg};">{sym}</span>')
    return f'<p style="margin:0;text-align:center;">{cells}</p>'

def map_head(title, sub):
    return (f'<section style="background:{DEEP};padding:20px 18px 18px;">'
            + node_row()
            + f'<p style="margin:12px 0 8px;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:#bfe3da;">' + L("你的公众号 · 家庭专线网图") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:10px 0 0;text-align:center;font-size:13px;color:#bfe3da;">'
            + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def join_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#2c424c;">'
        + rich("● " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px dashed {TEAL};'
            f'border-radius:14px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{DEEP};">'
            + L("🕸 " + title) + "</p>" + items + "</section></section>")

def node_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{TEAL};">' + L(f"接入节点 {no}") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {AMBER};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def line_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{DEEP};border-radius:14px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0 0 8px;font-size:12px;letter-spacing:4px;color:#bfe3da;">'
            + L("专线留言") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def map_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {DEEP};'
            f'padding:14px 20px;">' + body + node_row() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("网图标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="网图标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
