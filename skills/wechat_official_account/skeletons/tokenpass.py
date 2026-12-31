# 骨架：额度通行证（2026-12-30 按主题开发，微信小程序成长计划首用）
# 反常识框架：先推翻“10亿Token当通用API领”的误会，再讲谁能领、怎么领、怎么花。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER="#eef7f1"; INK="#17352a"; DEEP="#0b3d2e"; GREEN="#07c160"; GOLD="#e8a13a"; RED="#c8432b"; MUT="#6d7d74"
BOLD="color:#078a4b;font-weight:800;"
BODY="font-size:15px;line-height:1.9;color:#33463c;margin:0 0 12px;"
def para(t): return f'<p style="{BODY}">'+rich(t,BOLD)+"</p>"
def pass_head(title,sub):
    holes="".join(f'<span leaf="" style="display:inline-block;width:12px;height:12px;background:{PAPER};border-radius:999px;margin:0 7px;vertical-align:middle;"></span>' for _ in range(5))
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
      f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:#a9e8c6;">'+L("你的公众号 · 额度通行证")+"</p>"
      f'<p style="margin:14px 0 4px;">{holes}</p>'
      f'<p style="margin:8px 0;font-size:23px;font-weight:900;color:#ffffff;line-height:1.55;">'+L(title)+"</p>"
      f'<p style="margin:0;font-size:13px;color:#d9f2e4;">'+L(sub)+"</p></section>")
def open_block(paras):
    return f'<section style="background:{PAPER};padding:16px 20px 2px;">'+"".join(para(p) for p in paras)+"</section>"
def pass_section(label,title,paras):
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
      f'<p style="margin:0 0 6px;"><span leaf="" style="display:inline-block;background:{GREEN};color:#ffffff;font-size:12px;font-weight:900;border-radius:999px;padding:3px 12px;">'+L(label)+"</span></p>"
      f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};line-height:1.55;border-bottom:3px solid {GOLD};padding-bottom:8px;">'+L(title)+"</p>"
      +"".join(para(p) for p in paras)+"</section>")
def pass_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;"><section style="background:{DEEP};border-radius:12px;padding:16px 14px;text-align:center;">'
      f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;line-height:1.8;">'+L("「"+text+"」")+"</p></section></section>")
def pass_footer(lines):
    return (f'<section style="background:{PAPER};border-top:3px solid {GREEN};padding:14px 20px;">'+"".join(para(p) for p in lines)
      +f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'+L("通行证收好 · 明天见")+"</p></section>")
def caption_anchor(caption):
    return f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};text-align:center;background:{PAPER};">'+L("通行标注："+caption)+"</p>"
def fig(src,caption):
    return figure(src,caption,caption_prefix="通行标注：",caption_style=f"font-size:12px;color:{MUT};text-align:center;")
