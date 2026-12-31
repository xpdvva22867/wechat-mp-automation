# 骨架：夜灯充电台（2026-12-30 按主题开发，整夜充电反常识篇首用）
# 反常识框架：深夜床头牌头（月亮+电量曲线）→ 推翻习惯的结论先行
# → 开头金句命名 → 为什么想错/真凶/顺手拆误会/今晚做法逐节
# → 站队收尾。无效果速览、无四卖点平铺。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f3f1ea"
INK = "#23283d"
DEEP = "#1b2038"
LAMP = "#f2b84b"
MOON = "#8ea2d8"
RED = "#c8432b"
MUT = "#767b8c"
BOLD = "color:#b97a12;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#34384c;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def dock_head(title, sub):
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:15px;letter-spacing:4px;color:{LAMP};">'
            + L("☾ 你的公众号 · 夜灯充电台") + "</p>"
            f'<p style="margin:10px 0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:0 0 12px;font-size:13px;color:#c6cdea;">' + L(sub) + "</p>"
            f'<p style="margin:0;font-size:13px;color:{MOON};">'
            + L("23:00 插上 ━━━ 80% 停住 ━━━ 起床前补满") + "</p></section>")

def verdict_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def naming_quote(text):
    # 金句在开头命名，不放结尾
    return (f'<section style="background:{PAPER};padding:6px 20px 14px;">'
            f'<section style="background:#fff7e0;border:2px solid {LAMP};'
            f'border-radius:12px;padding:14px;text-align:center;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def dock_section(no, label, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{RED};">' + L(f"{label} · 0{no}") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {LAMP};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def dock_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {LAMP};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("☾ 夜灯关了，充电自己踩刹车") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("夜灯标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="夜灯标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
