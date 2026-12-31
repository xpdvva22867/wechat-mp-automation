# 骨架：午夜工具抽屉（2026-12-30 按主题开发，在线工具箱合集首用）
# 故事场景框架：深夜赶活逐个拉开抽屉，工具在场景里登场，无效果速览。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER="#f6f0e6"; INK="#33261a"; DEEP="#2b1d12"; WOOD="#b07a45"; TEAL="#0e7c86"; RED="#c8432b"; MUT="#8a7a66"
BOLD="color:#0e7c86;font-weight:800;"
BODY="font-size:15px;line-height:1.9;color:#3d3226;margin:0 0 12px;"
def para(t): return f'<p style="{BODY}">'+rich(t,BOLD)+"</p>"
def drawer_head(title,sub):
    knobs="".join(f'<span leaf="" style="display:inline-block;width:44px;height:10px;background:{WOOD};border-radius:5px;margin:0 8px;vertical-align:middle;"></span>' for _ in range(3))
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
      f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:#e8c9a0;">'+L("你的公众号 · 午夜工具抽屉")+"</p>"
      f'<p style="margin:14px 0 4px;">{knobs}</p>'
      f'<p style="margin:8px 0;font-size:23px;font-weight:900;color:#ffffff;line-height:1.55;">'+L(title)+"</p>"
      f'<p style="margin:0;font-size:13px;color:#e8d9c2;">'+L(sub)+"</p></section>")
def open_block(paras):
    return f'<section style="background:{PAPER};padding:16px 20px 2px;">'+"".join(para(p) for p in paras)+"</section>"
def drawer_section(time,label,title,paras):
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
      f'<p style="margin:0 0 6px;"><span leaf="" style="display:inline-block;background:{DEEP};color:#f2b84b;font-size:13px;font-weight:900;border-radius:999px;padding:3px 12px;">'+L(time)+f'</span><span leaf="" style="font-size:12px;font-weight:900;letter-spacing:2px;color:{RED};">'+L("　"+label)+"</span></p>"
      f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};line-height:1.55;border-bottom:3px solid {WOOD};padding-bottom:8px;">'+L(title)+"</p>"
      +"".join(para(p) for p in paras)+"</section>")
def drawer_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;"><section style="background:{DEEP};border-radius:12px;padding:16px 14px;text-align:center;">'
      f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;line-height:1.8;">'+L("「"+text+"」")+"</p></section></section>")
def drawer_footer(lines):
    return (f'<section style="background:{PAPER};border-top:3px solid {WOOD};padding:14px 20px;">'+"".join(para(p) for p in lines)
      +f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'+L("抽屉推回去 · 明天见")+"</p></section>")
def caption_anchor(caption):
    return f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};text-align:center;background:{PAPER};">'+L("抽屉标注："+caption)+"</p>"
def fig(src,caption):
    return figure(src,caption,caption_prefix="抽屉标注：",caption_style=f"font-size:12px;color:{MUT};text-align:center;")
