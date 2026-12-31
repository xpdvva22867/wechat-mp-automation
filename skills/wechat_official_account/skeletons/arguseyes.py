# 骨架：百眼观察哨（2026-12-28 按主题开发，Argus 篇首用）
# 整篇是一座百眼巨人的观察哨：眼睛阵列牌头（结论先行）→ 反常识开场
# → 观察记录逐节（眼位编号+判断句）→ 中段站队卡 → 朱红印章金句
# → 二选一站队收尾。图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f6efe3"      # 版画纸面
INK = "#1a1714"        # 木刻墨黑
RED = "#b3352b"        # 朱红印章
SAND = "#e8dcc4"
MUT = "#8a7d68"
BOLD = "color:#b3352b;font-weight:800;"
BODY = "font-size:15px;line-height:1.9;color:#2b2620;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def eyes_row(n=7):
    eyes = ""
    for i in range(n):
        eyes += ('<span leaf="" style="display:inline-block;width:26px;height:15px;'
                 'border:2px solid #1a1714;border-radius:50%;margin:0 5px;'
                 'text-align:center;line-height:13px;font-size:10px;color:#b3352b;">●</span>')
    return f'<p style="margin:0 0 14px;text-align:center;">{eyes}</p>'

def watch_head(title, verdict):
    return (f'<section style="background:{PAPER};border:3px solid {INK};'
            f'border-radius:4px;padding:22px 20px 18px;">'
            + eyes_row()
            + f'<p style="margin:0 0 8px;text-align:center;font-size:12px;'
              f'letter-spacing:4px;color:{MUT};">' + L("你的公众号 · 百眼观察哨") + "</p>"
            f'<p style="margin:0;font-size:24px;font-weight:900;color:{INK};'
            f'line-height:1.5;text-align:center;">' + L(title) + "</p>"
            f'<p style="margin:14px 0 0;padding:10px 12px;background:{INK};'
            f'color:#f6efe3;font-size:14px;font-weight:700;line-height:1.75;'
            f'text-align:center;">' + L("先说结论：" + verdict) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:18px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

EYES = ["第一只眼", "第二只眼", "第三只眼", "第四只眼"]

def watch_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;'
            f'letter-spacing:3px;color:{RED};">' + L("◉ " + EYES[no-1] + "看见的") + "</p>"
            f'<p style="margin:0 0 12px;font-size:18px;font-weight:900;color:{INK};'
            f'line-height:1.5;border-bottom:2px solid {INK};padding-bottom:8px;">'
            + L(title) + "</p>" + body + "</section>")

def stance_card(question, left, right):
    return (f'<section style="background:{PAPER};padding:12px 20px;">'
            f'<section style="border:2px dashed {INK};border-radius:4px;'
            f'padding:14px 16px;background:#fffaf0;">'
            f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'
            + L(question) + "</p>"
            f'<p style="margin:0;font-size:14px;line-height:1.8;color:#2b2620;">'
            + L("甲：" + left, "font-weight:800;color:#b3352b;")
            + L("　乙：" + right, "font-weight:800;") + "</p></section></section>")

def seal_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="border:3px solid {RED};border-radius:4px;'
            f'padding:16px 18px;text-align:center;background:#fdf6ec;">'
            f'<p style="margin:0;font-size:17px;font-weight:900;color:{RED};'
            f'line-height:1.8;">' + L(text) + "</p></section></section>")

def watch_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border:3px solid {INK};'
            f'border-top:none;border-radius:0 0 4px 4px;padding:8px 20px 12px;">'
            + body + eyes_row(5) + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("哨位标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="哨位标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
