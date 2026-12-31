# 骨架：旧机桌面（2026-12-28 按主题开发，homedroid 篇首用）
# 整篇是一块旧安卓手机桌面：状态栏 → 桌面时钟小组件（标题）→ 通知卡（痛点）
# → 应用图标墙（效果速览）→ 小组件卡逐节 → Dock 栏金句 → 滑动解锁互动收尾。
# 图片图上文下（common.figure），图注带「桌面标注」前缀。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

BG = "#0f2e2b"        # 深青壁纸
CARD = "#ffffff"
INK = "#22302d"
MUT = "#6b7a76"
ACC = "#0e9f8a"       # 安卓绿
BOLD = "color:#0b7a68;font-weight:700;"
BODY = "font-size:15px;line-height:1.85;color:#33413d;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def statusbar(date_line):
    left = L("你的公众号 · 旧机桌面", "font-size:12px;color:#bfe8df;letter-spacing:1px;")
    right = L("Wi-Fi ▂▄▆ 电量 100%", "font-size:12px;color:#bfe8df;")
    return (f'<section style="background:{BG};border-radius:18px 18px 0 0;padding:14px 18px 6px;">'
            f'<p style="margin:0;">{left}' + L("　·　Wi-Fi 满格 · 电量 100%", "font-size:12px;color:#bfe8df;") + "</p>"
            f'<p style="margin:6px 0 0;font-size:12px;color:#7fb8ad;">' + L(date_line) + "</p></section>")

def clock_widget(title, subtitle):
    return (f'<section style="background:{BG};padding:10px 18px 22px;">'
            f'<p style="margin:0;font-size:40px;font-weight:900;color:#ffffff;line-height:1.1;">' + L("21:47") + "</p>"
            f'<p style="margin:8px 0 0;font-size:22px;font-weight:900;color:#ffffff;line-height:1.45;">' + L(title) + "</p>"
            f'<p style="margin:8px 0 0;font-size:13px;color:#bfe8df;line-height:1.7;">' + L(subtitle) + "</p></section>")

def notification(text):
    return (f'<section style="background:#e7f4f1;border-radius:0 0 18px 18px;padding:16px 18px 6px;margin-bottom:18px;">'
            f'<p style="margin:0 0 8px;font-size:12px;color:{ACC};font-weight:700;">' + L("● 新通知 · 抽屉里的旧手机") + "</p>"
            + para(text) + "</section>")

def icon_wall(items):
    """items: [(图标字, 名称, 一句说明)] 效果速览图标墙。"""
    colors = ["#0e9f8a", "#e8632c", "#3b6fd4", "#8b5cf6"]
    cells = ""
    for i, (glyph, name, desc) in enumerate(items):
        cells += (f'<section style="background:{CARD};border:1px solid #dcebe7;border-radius:16px;'
                  f'padding:14px 12px;margin:0 0 10px;">'
                  f'<p style="margin:0;font-size:15px;line-height:1.7;color:{INK};">'
                  f'<span leaf="" style="background:{colors[i % 4]};color:#ffffff;font-weight:900;'
                  f'border-radius:10px;padding:2px 9px;">{glyph}</span> '
                  + L(name, "font-weight:800;") + L("　" + desc) + "</p></section>")
    head = (f'<p style="margin:0 0 10px;font-size:13px;font-weight:800;color:{ACC};letter-spacing:2px;">'
            + L("应用抽屉 · 效果速览") + "</p>")
    return f'<section style="margin:0 0 18px;">{head}{cells}</section>'

def widget_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{CARD};border:1px solid #dcebe7;border-radius:18px;'
            f'padding:18px 18px 8px;margin:0 0 6px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:800;color:{ACC};letter-spacing:2px;">'
            + L(f"小组件 {no}") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:800;color:{INK};line-height:1.5;">'
            + L(title) + "</p>" + body + "</section>")

def dock_quote(text):
    return (f'<section style="background:{BG};border-radius:18px;padding:20px 18px;margin:18px 0;">'
            f'<p style="margin:0 0 8px;font-size:12px;color:#7fb8ad;letter-spacing:2px;">' + L("Dock 栏 · 常驻一句话") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:800;color:#ffffff;line-height:1.75;">' + L(text) + "</p></section>")

def unlock_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:#e7f4f1;border-radius:18px;padding:18px 18px 8px;">'
            f'<p style="margin:0 0 12px;text-align:center;font-size:13px;font-weight:800;color:{ACC};">'
            + L("— 上滑解锁，评论区见 —") + "</p>" + body + "</section>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="桌面标注：",
                  caption_style="font-size:12px;color:#6b7a76;text-align:center;")
