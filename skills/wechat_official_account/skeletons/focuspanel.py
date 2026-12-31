# 骨架：场景开关面板（2026-12-30 按主题开发，专注模式篇首用）
# 整篇一块模式开关面板：模式药丸牌头 → 痛点 → 分拣清单（效果速览）
# → 开关逐节 → 面板铭牌金句 → 拨开关互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#eef6f1"
INK = "#17352b"
DEEP = "#123f33"
MINT = "#0a8f6a"
ORANGE = "#e86a2c"
MUT = "#6f857c"
BOLD = "color:#0a8f6a;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#2c423a;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def panel_head(title, sub):
    pills = "".join(
        f'<span leaf="" style="display:inline-block;background:{c};color:#ffffff;'
        f'border-radius:999px;padding:4px 14px;margin:0 4px;font-size:13px;'
        f'font-weight:800;">{t}</span>'
        for t, c in [("● 工作", MINT), ("○ 个人", "#3d6b5c"), ("○ 睡眠", "#5b7a8c")])
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:#9fd8c4;">'
            + L("你的公众号 · 场景开关面板") + "</p>"
            f'<p style="margin:10px 0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:0 0 14px;font-size:13px;color:#cfe8dc;">' + L(sub) + "</p>"
            f'<p style="margin:0;">{pills}</p></section>')

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def sort_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#2c423a;">'
        + rich("🔘 " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {MINT};'
            f'border-radius:12px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'
            + L("🎛 " + title) + "</p>" + items + "</section></section>")

def switch_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{ORANGE};">' + L(f"开关 0{no} / 04 · 已拨开") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {MINT};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def plate_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{DEEP};border-radius:12px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def panel_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {MINT};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("● 工作 ○ 个人 ○ 睡眠 · 面板待命") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("面板标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="面板标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
