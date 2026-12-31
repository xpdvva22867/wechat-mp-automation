# 骨架：文件传送带（2026-12-28 按主题开发，LocalSend 篇首用）
# 整篇是一条文件分拣传送带：传送带牌头 → 痛点开场 → 分拣清单（效果速览）
# → 包裹面单逐节 → 扫描金句条 → 签收互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f4f7f5"
INK = "#17352b"
TEAL = "#0a8f6a"
AMBER = "#e8a13a"
MUT = "#6d7f78"
BOLD = "color:#0a8f6a;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#2c3a35;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def belt_row():
    cells = ""
    for ch in "▣ ▣ ▣ ▣ ▣ ▣ ▣":
        cells += (f'<span leaf="" style="display:inline-block;width:12%;margin:0 1%;'
                  f'padding:8px 0;background:#ffffff;border:2px solid {INK};'
                  f'font-size:16px;color:{AMBER};text-align:center;">{ch}</span>')
    return f'<p style="margin:0 0 6px;text-align:center;">{cells}</p>'

def belt_head(title, sub):
    return (f'<section style="background:{INK};padding:20px 18px 16px;">'
            + belt_row()
            + f'<p style="margin:8px 0;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:#9fd8c3;">' + L("你的公众号 · 文件传送带") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:12px 0 0;text-align:center;font-size:13px;'
            f'color:#cfe8dd;line-height:1.7;">' + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def sort_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#2c3a35;">'
        + rich("▸ " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px dashed {TEAL};padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{TEAL};">'
            + L("◉ " + title) + "</p>" + items + "</section></section>")

def parcel_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{AMBER};">' + L(f"包裹 0{no} · 已上带") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {TEAL};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def scan_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{INK};padding:16px 14px;text-align:center;">'
            f'<p style="margin:0 0 8px;font-size:12px;letter-spacing:4px;color:#9fd8c3;">'
            + L("▮▮▯▮▯▯▮ 扫描通过") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def sign_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {INK};'
            f'padding:14px 20px;">' + body + belt_row() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("传送带标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="传送带标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
