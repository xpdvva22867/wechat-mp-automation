# 骨架：叠卡卡包（2026-12-29 按主题开发，叠号篇首用）
# 整篇是一个卡包：扇形叠卡牌头 → 痛点开场 → 卡包清单（效果速览）
# → 抽卡逐节 → 卡面金句 → 合上卡包互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f6f1ea"
INK = "#2b2118"
LEATHER = "#7a4a2b"
ORANGE = "#e86a2c"
TEAL = "#12836f"
MUT = "#8a7a68"
BOLD = "color:#e86a2c;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#3a3026;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def card_fan():
    cards = [("Muse", TEAL), ("ChatGPT", INK), ("Gemini", "#3b6fd4"), ("豆包", ORANGE)]
    cells = ""
    for name, bg in cards:
        cells += (f'<span leaf="" style="display:inline-block;margin:0 3px;'
                  f'padding:16px 10px 22px;background:{bg};border-radius:10px;'
                  f'font-size:13px;font-weight:900;color:#ffffff;">{name}</span>')
    return f'<p style="margin:0;text-align:center;">{cells}</p>'

def wallet_head(title, sub):
    return (f'<section style="background:{LEATHER};padding:20px 18px 18px;">'
            + card_fan()
            + f'<p style="margin:12px 0 8px;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:#f0d9c4;">' + L("你的公众号 · 叠卡卡包") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:10px 0 0;text-align:center;font-size:13px;color:#f0d9c4;">'
            + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def wallet_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#3a3026;">'
        + rich("▸ " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {LEATHER};'
            f'border-radius:14px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{LEATHER};">'
            + L("🪪 " + title) + "</p>" + items + "</section></section>")

def draw_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{TEAL};">' + L(f"抽出第 {no} 张卡") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {ORANGE};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def card_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{INK};border-radius:14px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0 0 8px;font-size:12px;letter-spacing:4px;color:#f0d9c4;">'
            + L("卡面烫金字") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def wallet_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {LEATHER};'
            f'padding:14px 20px;">' + body + card_fan() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("卡包标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="卡包标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
