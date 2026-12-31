# 骨架：放映控制条（2026-12-30 按主题开发，PotPlayer篇首用）
# 整篇是一台本地播放器：银幕牌头（播放键+进度条）→ 痛点开场 → 放映清单（效果速览）
# → 进度节点逐节 → 字幕条金句 → 片尾互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f6f2ea"
INK = "#2b2118"
DEEP = "#191410"
AMBER = "#e8a13a"
RED = "#c8432b"
MUT = "#8a7a68"
BOLD = "color:#b3541e;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#3d332a;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def progress(pct=38):
    return (f'<p style="margin:14px 0 0;font-size:12px;color:#cbb99f;">'
            + L("▶ 00:00") + f'<span leaf="" style="display:inline-block;vertical-align:middle;'
            f'width:62%;height:6px;background:#4a3d2f;border-radius:3px;margin:0 8px;">'
            f'<span leaf="" style="display:inline-block;width:{pct}%;height:6px;'
            f'background:{AMBER};border-radius:3px;"></span></span>'
            + L("倍速 · 字幕 · 截图") + "</p>")

def screen_head(title, sub):
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:34px;color:{AMBER};">' + L("▶") + "</p>"
            f'<p style="margin:8px 0;font-size:12px;letter-spacing:4px;color:#cbb99f;">'
            + L("你的公众号 · 本地放映厅") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:10px 0 0;font-size:13px;color:#e8dcc8;">'
            + L(sub) + "</p>" + progress() + "</section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def playlist_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#3d332a;">'
        + rich("▶ " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {DEEP};'
            f'border-radius:6px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'
            + L("🎬 " + title) + "</p>" + items + "</section></section>")

def chapter_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{RED};">' + L(f"进度节点 {no} / 4") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {AMBER};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def subtitle_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{DEEP};border-radius:6px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def player_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {DEEP};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("⏮ ▶ ⏭ · 片尾") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("银幕标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="银幕标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
