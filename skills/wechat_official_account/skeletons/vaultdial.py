# 骨架：保险库转盘（2026-12-30 按主题开发，Vaultwarden篇首用）
# 整篇是一扇钢制保险库门：转盘牌头（拨盘刻度+大标题）→ 痛点开场 → 入库清单（效果速览）
# → 拨号逐节 → 库门铭牌金句 → 关门上锁互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#eef1f4"
INK = "#1c2733"
STEEL = "#22384a"
BRASS = "#c9973f"
TEAL = "#0e7c86"
MUT = "#7a8794"
BOLD = "color:#0e7c86;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#33414e;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def dial_head(title, sub):
    return (f'<section style="background:{STEEL};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:34px;color:{BRASS};">' + L("◎") + "</p>"
            f'<p style="margin:8px 0;font-size:12px;letter-spacing:4px;color:#b9c9d6;">'
            + L("你的公众号 · 家庭保险库") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:10px 0 0;font-size:13px;color:#d7e3ec;">'
            + L(sub) + "</p>"
            f'<p style="margin:14px 0 0;font-size:12px;color:#b9c9d6;">'
            + L("0 · 10 · 20 · 30 · 40 · 50 · 60 · 70 · 80 · 90") + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def inventory_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#33414e;">'
        + rich("🔐 " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {STEEL};'
            f'border-radius:6px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'
            + L("🗄 " + title) + "</p>" + items + "</section></section>")

def dial_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{TEAL};">' + L(f"拨号 {no} / 4") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {BRASS};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def plate_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{STEEL};border-radius:6px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def vault_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {STEEL};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("◎ 关门 · 上锁 · 拨乱转盘") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("库门标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="库门标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
