# 骨架：客厅大屏遥控器（2026-12-28 按主题开发，手机投屏篇首用）
# 整篇是一台客厅电视：电视框牌头（信号源 HDMI 式小字+大标题）→ 小屏痛点开场
# → 节目单（效果速览）→ 遥控器按键逐节（电源/方向/确认/返回）→ 字幕条金句
# → 片尾字幕互动收尾。图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SCREEN = "#101820"     # 电视屏深底
FRAME = "#1f2933"
AMBER = "#f5b942"      # 遥控指示灯黄
TEAL = "#12b5a5"
INK = "#1c252e"
MUT = "#7a8794"
WALL = "#eef1f4"       # 客厅墙面
BOLD = "color:#0b7a6e;font-weight:700;"
BODY = "font-size:15px;line-height:1.85;color:#26313c;margin:0 0 10px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def tv_head(title, subtitle):
    return (f'<section style="background:{FRAME};border-radius:20px 20px 0 0;padding:14px 14px 0;">'
            f'<section style="background:{SCREEN};border-radius:12px;padding:22px 20px 24px;">'
            f'<p style="margin:0 0 14px;font-size:12px;color:{AMBER};letter-spacing:2px;">'
            + L("信号源 · 手机投屏　● 已连接") + "</p>"
            f'<p style="margin:0;font-size:24px;font-weight:900;color:#ffffff;line-height:1.45;">'
            + L(title) + "</p>"
            f'<p style="margin:10px 0 0;font-size:13px;color:#b9c6d2;line-height:1.7;">'
            + L(subtitle) + "</p></section>"
            f'<p style="margin:0;padding:8px 0 10px;text-align:center;font-size:12px;color:#9fb0bf;">'
            + L("你的公众号 · 客厅大屏") + "</p></section>")

def pain_open(text):
    return (f'<section style="background:{WALL};padding:18px 20px 4px;">' + para(text) + "</section>")

def program_guide(items):
    cells = ""
    for glyph, name, desc in items:
        cells += (f'<p style="margin:0 0 8px;font-size:15px;line-height:1.7;color:{INK};">'
                  f'<span leaf="" style="color:{TEAL};font-weight:900;">{glyph}</span> '
                  + L(name, "font-weight:800;") + L("　" + desc) + "</p>")
    return (f'<section style="background:{WALL};padding:8px 20px 12px;">'
            f'<section style="background:#ffffff;border-radius:14px;padding:16px 16px 8px;'
            f'box-shadow:0 2px 8px rgba(16,24,32,0.08);">'
            f'<p style="margin:0 0 10px;font-size:13px;font-weight:800;color:{TEAL};letter-spacing:2px;">'
            + L("节目单 · 效果速览") + "</p>" + cells + "</section></section>")

KEYS = ["电源键", "方向键", "确认键", "返回键"]

def remote_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{WALL};padding:8px 20px 2px;">'
            f'<section style="background:#ffffff;border-radius:14px;padding:16px 16px 6px;'
            f'box-shadow:0 2px 8px rgba(16,24,32,0.08);">'
            f'<p style="margin:0 0 8px;">'
            f'<span leaf="" style="background:{SCREEN};color:#ffffff;font-size:12px;font-weight:800;'
            f'border-radius:999px;padding:4px 12px;">{KEYS[no-1]}</span></p>'
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:800;color:{INK};line-height:1.5;">'
            + L(title) + "</p>" + body + "</section></section>")

def subtitle_quote(text):
    return (f'<section style="background:{WALL};padding:14px 20px;">'
            f'<section style="background:{SCREEN};border-radius:8px;padding:16px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:800;color:#ffffff;line-height:1.75;">'
            + L(text) + "</p></section></section>")

def credits_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{WALL};border-radius:0 0 20px 20px;padding:6px 20px 10px;">'
            + body + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:10px 0 14px;font-size:12px;color:{MUT};text-align:center;background:{WALL};">'
            + L("大屏标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="大屏标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
