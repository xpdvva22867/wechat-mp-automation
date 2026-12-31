# 骨架：便利贴队列（2026-12-28 按主题开发，Ditto 篇首用）
# 整篇是一面软木板便利贴墙：软木板牌头（图钉+标题便利贴）→ 被覆盖的通知贴（痛点）
# → 便利贴墙（效果速览）→ 彩色便利贴逐节（图钉+编号）→ 深色金句贴 → 撕下留言收尾。
# 图片图上文下；预览复制版不带图片占位，caption_anchor() 只留图注作插入锚点，
# 补图时把真图插到图注正上方相邻处，图注落在图片正下方。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

CORK = "#b07d4f"      # 软木板
CORK_D = "#8a5a33"
INK = "#3d2f1e"
MUT = "#8a7a63"
ACC = "#d9480f"       # 图钉红橙
BOLD = "color:#c2410c;font-weight:700;"
BODY = "font-size:15px;line-height:1.85;color:#4a3b28;margin:0 0 12px;"
NOTE_COLORS = ["#fff3a6", "#ffd6e0", "#c8f2d8", "#cfe4ff"]  # 黄/粉/绿/蓝便利贴

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def board_head(kicker, title, subtitle):
    return (f'<section style="background:{CORK};border-radius:18px 18px 0 0;padding:20px 18px 24px;">'
            f'<p style="margin:0 0 14px;font-size:12px;color:#f7e3c8;letter-spacing:2px;">'
            + L("📌 " + kicker) + "</p>"
            f'<section style="background:#fff3a6;border-radius:4px;padding:20px 18px;'
            f'box-shadow:0 4px 10px rgba(0,0,0,0.18);">'
            f'<p style="margin:0;text-align:center;font-size:13px;color:{ACC};">' + L("●") + "</p>"
            f'<p style="margin:6px 0 0;font-size:23px;font-weight:900;color:{INK};line-height:1.45;">'
            + L(title) + "</p>"
            f'<p style="margin:8px 0 0;font-size:13px;color:#7a6420;line-height:1.7;">'
            + L(subtitle) + "</p></section></section>")

def overwritten_note(text):
    return (f'<section style="background:#fdf6e9;border-radius:0 0 18px 18px;padding:18px 18px 6px;margin-bottom:18px;">'
            f'<p style="margin:0 0 8px;font-size:12px;color:{ACC};font-weight:800;letter-spacing:1px;">'
            + L("✂ 刚被覆盖的那一张") + "</p>" + para(text) + "</section>")

def note_wall(items):
    """items: [(贴字, 名称, 一句说明)] 效果速览便利贴墙。"""
    cells = ""
    for i, (glyph, name, desc) in enumerate(items):
        cells += (f'<section style="background:{NOTE_COLORS[i % 4]};border-radius:4px;'
                  f'padding:14px 14px 12px;margin:0 0 10px;box-shadow:0 2px 6px rgba(0,0,0,0.10);">'
                  f'<p style="margin:0;font-size:15px;line-height:1.7;color:{INK};">'
                  f'<span leaf="" style="color:{ACC};font-weight:900;">● {glyph}</span> '
                  + L(name, "font-weight:800;") + L("　" + desc) + "</p></section>")
    head = (f'<p style="margin:0 0 10px;font-size:13px;font-weight:800;color:{CORK_D};letter-spacing:2px;">'
            + L("便利贴墙 · 效果速览") + "</p>")
    return f'<section style="margin:0 0 18px;">{head}{cells}</section>'

def note_section(no, title, paras):
    color = NOTE_COLORS[(no - 1) % 4]
    body = "".join(para(p) for p in paras)
    return (f'<section style="background:{color};border-radius:4px;padding:18px 18px 8px;'
            f'margin:0 0 6px;box-shadow:0 2px 6px rgba(0,0,0,0.10);">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:800;color:{ACC};letter-spacing:2px;">'
            + L(f"● 便利贴 {no:02d}") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:800;color:{INK};line-height:1.5;">'
            + L(title) + "</p>" + body + "</section>")

def pinned_quote(text):
    return (f'<section style="background:{INK};border-radius:4px;padding:20px 18px;margin:18px 0;'
            f'box-shadow:0 4px 10px rgba(0,0,0,0.18);">'
            f'<p style="margin:0 0 8px;font-size:12px;color:#e8c98a;letter-spacing:2px;">'
            + L("📌 钉在最上面的一张") + "</p>"
            f'<p style="margin:0;font-size:17px;font-weight:800;color:#fff7e0;line-height:1.75;">'
            + L(text) + "</p></section>")

def tear_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:#fdf6e9;border-radius:18px;padding:18px 18px 8px;">'
            f'<p style="margin:0 0 12px;text-align:center;font-size:13px;font-weight:800;color:{CORK_D};">'
            + L("— 撕一张留言，评论区见 —") + "</p>" + body + "</section>")

def caption_anchor(caption):
    """预览复制版：不带图片占位，只留图注作锚点（补图插到图注正上方）。"""
    return (f'<p style="margin:10px 0 18px;font-size:12px;color:{MUT};text-align:center;">'
            + L("便利贴标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="便利贴标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
