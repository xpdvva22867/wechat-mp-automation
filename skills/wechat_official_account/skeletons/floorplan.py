# 骨架：户型信号图（2026-12-28 按主题开发，全屋 WiFi 篇首用）
# 整篇是一张装修户型图纸：房间格牌头 → 提问筛选开场 → 双栏对照表
# → 图纸标注逐节对打 → 尺寸线金句 → 晒户型收尾。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#eef4f8"   # 图纸浅蓝
INK = "#17324a"     # 图纸墨蓝
TEAL = "#0e7c86"    # Mesh 青
ORANGE = "#d96c27"  # AC+AP 橙
MUT = "#6b7f8f"
BOLD = "color:#0e7c86;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#263645;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def rooms_row():
    rooms = [("客厅", TEAL), ("主卧", INK), ("书房", ORANGE), ("次卧", INK)]
    cells = ""
    for name, color in rooms:
        cells += (f'<span leaf="" style="display:inline-block;width:21%;margin:0 1%;'
                  f'padding:10px 0;border:2px solid {INK};background:#ffffff;'
                  f'font-size:13px;font-weight:800;color:{color};text-align:center;">'
                  f'{name} ◉</span>')
    return f'<p style="margin:0 0 14px;text-align:center;">{cells}</p>'

def plan_head(title, sub):
    return (f'<section style="background:{PAPER};border:3px solid {INK};'
            f'padding:20px 18px 16px;">'
            + rooms_row()
            + f'<p style="margin:0 0 8px;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:{MUT};">' + L("你的公众号 · 户型信号图") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:{INK};'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:12px 0 0;text-align:center;font-size:13px;'
            f'color:{MUT};line-height:1.7;">' + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def versus_card(left_title, left_rows, right_title, right_rows):
    def col(title, rows, color):
        items = "".join(
            f'<p style="margin:0 0 7px;font-size:13px;line-height:1.7;color:#263645;">'
            + L("· " + r) + "</p>" for r in rows)
        return (f'<section style="display:inline-block;width:47%;vertical-align:top;'
                f'margin:0 1%;background:#ffffff;border:2px solid {color};'
                f'padding:12px 10px;">'
                f'<p style="margin:0 0 9px;font-size:15px;font-weight:900;'
                f'color:{color};text-align:center;">' + L(title) + "</p>"
                + items + "</section>")
    return (f'<section style="background:{PAPER};padding:8px 14px 14px;text-align:center;">'
            + col(left_title, left_rows, TEAL)
            + col(right_title, right_rows, ORANGE) + "</section>")

MARKS = ["标注一", "标注二", "标注三", "标注四"]

def plan_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{ORANGE};">' + L("⌖ 图纸" + MARKS[no-1]) + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:2px dashed {INK};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def ruler_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<p style="margin:0 0 6px;font-size:12px;color:{MUT};text-align:center;">'
            + L("◀ ───────── 尺寸线 ───────── ▶") + "</p>"
            f'<section style="border-top:3px solid {INK};border-bottom:3px solid {INK};'
            f'padding:14px 10px;text-align:center;background:#ffffff;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def plan_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border:3px solid {INK};'
            f'border-top:none;padding:8px 20px 14px;">' + body + rooms_row() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("图纸标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="图纸标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
