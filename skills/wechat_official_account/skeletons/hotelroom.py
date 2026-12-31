# 骨架：深夜入住房卡（2026-12-30 按主题开发，住酒店查隐藏摄像头篇首用）
# 故事场景框架：整篇是一次深夜入住的五分钟——门挂牌牌头 → 23:00 刷开房门
# → 按分钟推进的场景段（方法在故事里登场，无效果速览、无卖点小标题）
# → 门牌金句 → 征集经历收尾。图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f5f1e8"
INK = "#22304a"
DEEP = "#16233d"
AMBER = "#e8a13a"
RED = "#c8432b"
MUT = "#7d8494"
BOLD = "color:#c8432b;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#33405a;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def room_head(title, sub):
    return (f'<section style="background:{DEEP};padding:20px 18px 18px;text-align:center;'
            f'border-radius:0 0 18px 18px;">'
            f'<p style="margin:0;font-size:22px;color:{AMBER};">' + L("○") + "</p>"
            f'<p style="margin:2px 0 0;font-size:13px;letter-spacing:4px;color:{AMBER};font-weight:800;">'
            + L("请勿打扰 · 先别躺下") + "</p>"
            f'<p style="margin:12px 0 8px;font-size:23px;font-weight:900;color:#ffffff;line-height:1.55;">'
            + L(title) + "</p>"
            f'<p style="margin:0;font-size:13px;color:#c9d2e4;">' + L(sub) + "</p>"
            f'<p style="margin:12px 0 0;font-size:12px;letter-spacing:3px;color:#8fa0bd;">'
            + L("你的公众号 · 深夜入住") + "</p></section>")

def scene_block(clock, place, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:14px 20px 2px;">'
            f'<p style="margin:0 0 10px;">'
            f'<span leaf="" style="display:inline-block;background:{DEEP};color:{AMBER};'
            f'border-radius:999px;padding:3px 14px;font-size:13px;font-weight:900;'
            f'letter-spacing:2px;">{clock}</span>'
            f'<span leaf="" style="font-size:13px;color:{MUT};font-weight:700;">　{place}</span></p>'
            + body + "</section>")

def door_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{DEEP};border-radius:14px;padding:16px 14px;text-align:center;">'
            f'<p style="margin:0 0 6px;font-size:12px;letter-spacing:4px;color:{AMBER};font-weight:800;">'
            + L("门 牌 上 的 话") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;line-height:1.8;">'
            + L("「" + text + "」") + "</p></section></section>")

def room_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {AMBER};padding:14px 20px;">'
            + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("23:05 · 灯关了，晚安") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};text-align:center;'
            f'background:{PAPER};">' + L("房内标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="房内标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
