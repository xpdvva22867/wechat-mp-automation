# 骨架：文件救援聊天（2026-12-28 按主题开发，微信文件过期篇首用）
# 整篇是一段微信聊天界面：顶栏（返回箭头+群名）→ 文件卡气泡（已过期）→ 系统消息
# → 救援清单气泡（效果速览）→ 白/绿气泡逐节（三招+边界）→ 绿色金句气泡 → 输入框收尾。
# 图片图上文下；预览复制版不带图片占位，caption_anchor() 只留图注作插入锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

BG = "#ededed"        # 微信聊天底
GREEN = "#95ec69"     # 自己气泡
GREEN_D = "#07c160"   # 微信绿
INK = "#1a1a1a"
MUT = "#8a8a8a"
BOLD = "color:#07864a;font-weight:700;"
BODY = "font-size:15px;line-height:1.85;color:#222222;margin:0 0 10px;"

def para(text):
    return f'<p style="{BODY}">' + rich(text, BOLD) + "</p>"

def chat_head(title, subtitle):
    return (f'<section style="background:#f7f7f7;border-radius:18px 18px 0 0;padding:16px 18px 18px;'
            f'border-bottom:1px solid #e0e0e0;">'
            f'<p style="margin:0 0 12px;font-size:13px;color:{INK};">'
            + L("〈　文件救援群（3）") + L("　　　　　　　　　···", f"color:{MUT};") + "</p>"
            f'<p style="margin:0;font-size:23px;font-weight:900;color:{INK};line-height:1.45;">'
            + L(title) + "</p>"
            f'<p style="margin:8px 0 0;font-size:13px;color:{MUT};line-height:1.7;">'
            + L(subtitle) + "</p></section>")

def expired_file(text):
    return (f'<section style="background:{BG};padding:18px 18px 6px;">'
            f'<section style="background:#ffffff;border-radius:8px;padding:14px 16px;margin:0 40px 12px 0;'
            f'box-shadow:0 1px 3px rgba(0,0,0,0.08);">'
            f'<p style="margin:0;font-size:15px;color:{INK};">' + L("📄 季度报表-终版.xlsx") + "</p>"
            f'<p style="margin:6px 0 0;font-size:12px;color:#e64340;">' + L("文件已过期或已被清理") + "</p></section>"
            + para(text) + "</section>")

def rescue_list(items):
    cells = ""
    for glyph, name, desc in items:
        cells += (f'<p style="margin:0 0 8px;font-size:15px;line-height:1.7;color:{INK};">'
                  f'<span leaf="" style="color:{GREEN_D};font-weight:900;">{glyph}</span> '
                  + L(name, "font-weight:800;") + L("　" + desc) + "</p>")
    return (f'<section style="background:{BG};padding:6px 18px 12px;">'
            f'<section style="background:#ffffff;border-radius:8px;padding:16px 16px 8px;margin:0 30px 6px 0;'
            f'box-shadow:0 1px 3px rgba(0,0,0,0.08);">'
            f'<p style="margin:0 0 10px;font-size:13px;font-weight:800;color:{GREEN_D};letter-spacing:2px;">'
            + L("救援清单 · 效果速览") + "</p>" + cells + "</section></section>")

def bubble_section(no, title, paras):
    body = "".join(para(p) for p in paras)
    mine = no % 2 == 0
    bg = GREEN if mine else "#ffffff"
    margin = "margin:0 0 6px 30px;" if mine else "margin:0 30px 6px 0;"
    return (f'<section style="background:{BG};padding:8px 18px 2px;">'
            f'<section style="background:{bg};border-radius:8px;padding:16px 16px 6px;{margin}'
            f'box-shadow:0 1px 3px rgba(0,0,0,0.08);">'
            f'<p style="margin:0 0 6px;font-size:12px;font-weight:800;color:{GREEN_D};letter-spacing:2px;">'
            + L(f"第 {no} 招" if no <= 3 else "先说清边界") + "</p>"
            f'<p style="margin:0 0 12px;font-size:17px;font-weight:800;color:{INK};line-height:1.5;">'
            + L(title) + "</p>" + body + "</section></section>")

def green_quote(text):
    return (f'<section style="background:{BG};padding:14px 18px;">'
            f'<section style="background:{GREEN};border-radius:8px;padding:18px 16px;margin:0 0 0 40px;'
            f'box-shadow:0 1px 3px rgba(0,0,0,0.10);">'
            f'<p style="margin:0;font-size:17px;font-weight:800;color:#0b3d20;line-height:1.75;">'
            + L(text) + "</p></section></section>")

def input_footer(lines):
    body = "".join(para(p) for p in lines)
    return (f'<section style="background:#f7f7f7;border-radius:0 0 18px 18px;padding:16px 18px 8px;'
            f'border-top:1px solid #e0e0e0;">'
            f'<p style="margin:0 0 12px;background:#ffffff;border-radius:6px;padding:10px 14px;'
            f'font-size:13px;color:{MUT};">' + L("说说你丢过什么文件……　😊　＋") + "</p>"
            + body + "</section>")

def caption_anchor(caption):
    return (f'<p style="margin:10px 0 14px;font-size:12px;color:{MUT};text-align:center;background:{BG};">'
            + L("聊天标注：" + caption) + "</p>")

def fig(src, caption):
    return figure(src, caption, caption_prefix="聊天标注：",
                  caption_style=f"font-size:12px;color:{MUT};text-align:center;")
