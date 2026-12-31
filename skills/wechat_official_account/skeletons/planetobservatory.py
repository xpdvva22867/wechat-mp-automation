# 骨架：微缩星球观测站（2026-12-29 按主题开发，口袋文明篇首用）
# 整篇是一座造物主观测站：星球轨道牌头 → 好奇开场 → 观测清单（效果速览）
# → 图层逐节 → 星轨金句 → 离线简报互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#eef0fb"
INK = "#1d2145"
NIGHT = "#23255e"
VIOLET = "#6d5df0"
GOLD = "#f2b84b"
TEAL = "#1fa8a0"
MUT = "#7a7fa8"
BOLD = "color:#6d5df0;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#33365c;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def planet_row():
    cells = ""
    for sym, bg in [("◐", TEAL), ("◑", VIOLET), ("●", GOLD), ("◍", "#4f7de0")]:
        cells += (f'<span leaf="" style="display:inline-block;margin:0 6px;'
                  f'font-size:26px;color:{bg};">{sym}</span>')
    return f'<p style="margin:0;text-align:center;">{cells}</p>'

def observatory_head(title, sub):
    return (f'<section style="background:{NIGHT};padding:20px 18px 18px;">'
            + planet_row()
            + f'<p style="margin:12px 0 8px;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:#c9c6f5;">' + L("你的公众号 · 微缩星球观测站") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:10px 0 0;text-align:center;font-size:13px;color:#c9c6f5;">'
            + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def observe_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#33365c;">'
        + rich("✦ " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {NIGHT};'
            f'border-radius:14px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{NIGHT};">'
            + L("🔭 " + title) + "</p>" + items + "</section></section>")

def layer_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{TEAL};">' + L(f"切换图层 {no}") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {GOLD};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def orbit_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{NIGHT};border-radius:14px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0 0 8px;font-size:12px;letter-spacing:4px;color:#c9c6f5;">'
            + L("星轨留言") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def observatory_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {NIGHT};'
            f'padding:14px 20px;">' + body + planet_row() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("观测标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="观测标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
