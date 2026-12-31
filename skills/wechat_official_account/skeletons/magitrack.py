# 骨架：声画同轨（2026-12-30 按主题开发，MAGI-2篇首用）
# 整篇一条双轨时间轴：画面轨+声音轨牌头 → 热点开场 → 同轨清单（效果速览）
# → 时间码逐节 → 波形金句 → 停机互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f4f1fa"
INK = "#241a3d"
NIGHT = "#1d1433"
VIOLET = "#6c4cf1"
PINK = "#e84a7f"
TEAL = "#0e9f8a"
MUT = "#7d7594"
BOLD = "color:#6c4cf1;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#38304f;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def track_head(title, sub):
    return (f'<section style="background:{NIGHT};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:#b7a8e8;">'
            + L("你的公众号 · 声画同轨") + "</p>"
            f'<p style="margin:10px 0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:0;font-size:13px;color:#d9d0f2;">' + L(sub) + "</p>"
            f'<p style="margin:14px 0 0;font-size:12px;color:{PINK};">'
            + L("画面轨 ▸▸▸▸▸▸▸▸▸▸") + "</p>"
            f'<p style="margin:4px 0 0;font-size:12px;color:{TEAL};">'
            + L("声音轨 ♪♪♪♪♪♪♪♪♪♪") + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def track_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#38304f;">'
        + rich("🎬 " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {VIOLET};'
            f'border-radius:6px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'
            + L("🎞 " + title) + "</p>" + items + "</section></section>")

def track_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{PINK};">' + L(f"时间码 0{no}:00 / 04:00") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {VIOLET};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def wave_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{NIGHT};border-radius:6px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def track_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {VIOLET};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("▸ 声画同轨 · 停机") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("同轨标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="同轨标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
