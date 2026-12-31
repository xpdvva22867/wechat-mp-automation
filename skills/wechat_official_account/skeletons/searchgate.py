# 骨架：任意门搜索框（2026-12-29 按主题开发，uTools 篇首用）
# 整篇是一个全局呼出的命令面板：键帽牌头（Alt+空格）→ 痛点开场
# → 指令清单（效果速览）→ 指令逐节 → 回车金句条 → 输入框互动收尾。定版模式。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f3f1fb"
INK = "#241b4d"
VIOLET = "#6c4cf1"
KEY = "#ffc53d"
MUT = "#7a7396"
BOLD = "color:#6c4cf1;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#33304a;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def keycap_row():
    caps = [("Alt", KEY), ("空格", "#ffffff"), ("⌕", "#ffffff"), ("⏎", KEY)]
    cells = ""
    for ch, bg in caps:
        cells += (f'<span leaf="" style="display:inline-block;margin:0 4px;'
                  f'padding:7px 16px;background:{bg};border:2px solid {INK};'
                  f'border-radius:9px;font-size:15px;font-weight:900;color:{INK};'
                  f'text-align:center;">{ch}</span>')
    return f'<p style="margin:0 0 6px;text-align:center;">{cells}</p>'

def gate_head(title, sub):
    return (f'<section style="background:{INK};padding:20px 18px 16px;">'
            + keycap_row()
            + f'<p style="margin:8px 0;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:#b9aef5;">' + L("你的公众号 · 任意门搜索框") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;text-align:center;">' + L(title) + "</p>"
            f'<section style="background:#ffffff;border-radius:12px;margin:14px 4px 0;'
            f'padding:10px 14px;">'
            f'<p style="margin:0;font-size:14px;color:{MUT};">'
            + L("⌕　") + f'<span leaf="" style="color:{INK};font-weight:700;">'
            + L(sub) + "</span>" + L("　▏") + "</p></section></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def command_card(title, rows):
    items = "".join(
        f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#33304a;">'
        + rich("⏎ " + r, BOLD) + "</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;">'
            f'<section style="background:#ffffff;border:2px solid {VIOLET};'
            f'border-radius:14px;padding:14px 16px;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{VIOLET};">'
            + L("⌕ " + title) + "</p>" + items + "</section></section>")

def command_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{VIOLET};">' + L(f"指令 0{no} · 已执行") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {KEY};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def enter_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{INK};border-radius:14px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0 0 8px;font-size:12px;letter-spacing:4px;color:#b9aef5;">'
            + L("⏎ 按下回车") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def input_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {INK};'
            f'padding:14px 20px;">' + body + keycap_row() + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("搜索框标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="搜索框标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
