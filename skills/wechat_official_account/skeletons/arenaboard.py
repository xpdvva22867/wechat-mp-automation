# 骨架：擂台记分牌（2026-12-30 按主题开发，Jellyfin vs Plex 擂台篇首用）
# 整篇一场拳击擂台：红蓝角对阵牌头 → 开场白（无效果速览）→ 五回合逐回合判胜负
# （回合条+胜负章+实时比分）→ 裁判判词金句 → 按人群站队收尾。
# 与场景开关面板区别：无清单卡、无开关组件，推进靠比分悬念。图上文下；预览不带图片占位。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER = "#f4f1ea"
INK = "#1c2430"
DEEP = "#14213d"
BLUE = "#1d5fae"   # Jellyfin 蓝角
RED = "#c0392b"    # Plex 红角
GOLD = "#e8a13a"
MUT = "#7a7f8a"
BOLD = "color:#14213d;font-weight:800;background:#fdeec9;"
BODY = "font-size:15px;line-height:1.9;color:#333a45;margin:0 0 12px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def arena_head(title, sub):
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
            f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:{GOLD};">'
            + L("你的公众号 · 擂台记分牌") + "</p>"
            f'<p style="margin:12px 0 6px;">'
            f'<span leaf="" style="display:inline-block;background:{BLUE};color:#ffffff;'
            f'border-radius:6px;padding:5px 14px;font-size:14px;font-weight:900;">蓝角 Jellyfin</span>'
            f'<span leaf="" style="display:inline-block;color:{GOLD};font-size:18px;'
            f'font-weight:900;padding:0 8px;">VS</span>'
            f'<span leaf="" style="display:inline-block;background:{RED};color:#ffffff;'
            f'border-radius:6px;padding:5px 14px;font-size:14px;font-weight:900;">红角 Plex</span></p>'
            f'<p style="margin:10px 0;font-size:23px;font-weight:900;color:#ffffff;'
            f'line-height:1.55;">' + L(title) + "</p>"
            f'<p style="margin:0;font-size:13px;color:#c9d4e8;">' + L(sub) + "</p></section>")

def open_block(paras):
    return (f'<section style="background:{PAPER};padding:16px 20px 2px;">'
            + "".join(para(p) for p in paras) + "</section>")

def round_section(no, name, verdict, score, paras):
    # verdict: (胜者文案, 颜色)
    vtext, vcolor = verdict
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
            f'<p style="margin:0 0 8px;">'
            f'<span leaf="" style="display:inline-block;background:{DEEP};color:#ffffff;'
            f'border-radius:4px;padding:3px 10px;font-size:12px;font-weight:900;'
            f'letter-spacing:2px;">第{no}回合</span>'
            f'<span leaf="" style="display:inline-block;background:{vcolor};color:#ffffff;'
            f'border-radius:4px;padding:3px 10px;margin-left:6px;font-size:12px;'
            f'font-weight:900;">{vtext}</span>'
            f'<span leaf="" style="display:inline-block;color:{MUT};font-size:12px;'
            f'font-weight:800;margin-left:8px;">比分 {score}</span></p>'
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};'
            f'line-height:1.55;border-bottom:3px solid {GOLD};padding-bottom:8px;">'
            + L(name) + "</p>" + body + "</section>")

def judge_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;">'
            f'<section style="background:{DEEP};border-radius:8px;padding:16px 14px;'
            f'text-align:center;">'
            f'<p style="margin:0 0 6px;font-size:12px;letter-spacing:3px;color:{GOLD};">'
            + L("裁判判词") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;'
            f'line-height:1.8;">' + L("「" + text + "」") + "</p></section></section>")

def arena_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:{PAPER};border-top:3px solid {GOLD};'
            f'padding:14px 20px;">' + body +
            f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'
            + L("蓝角 Jellyfin · 红角 Plex · 终场比分 3 比 1") + "</p></section>")

def caption_anchor(caption):
    return (f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};'
            f'text-align:center;background:{PAPER};">'
            + L("擂台标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="擂台标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
