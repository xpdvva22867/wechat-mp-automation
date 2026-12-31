# 骨架：声波速记本（2026-12-30 按主题开发，通义听悟篇首用）
# 整篇一本会议速记本：声波牌头 → 对话痛点 → 速记清单（效果速览）
# → 记录逐节 → 待办勾选金句 → 核对清单收尾。现公式轮回。
# 图上文下；预览复制版不带图片占位，只留图注锚点。
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

PAPER="#f2f5fb"; INK="#1c2b4a"; DEEP="#16294d"; BLUE="#2563eb"; CYAN="#0ea5b7"; ORANGE="#e86a2c"; MUT="#71809a"
BOLD="color:#2563eb;font-weight:800;"
BODY="font-size:15px;line-height:1.9;color:#2c3a55;margin:0 0 12px;"
def para(t): return f'<p style="{BODY}">'+rich(t,BOLD)+"</p>"
def wave_head(title,sub):
    bars="".join(f'<span leaf="" style="display:inline-block;width:5px;height:{h}px;background:{c};border-radius:3px;margin:0 2px;vertical-align:middle;"></span>' for h,c in [(18,CYAN),(34,"#7dd3fc"),(52,ORANGE),(28,CYAN),(44,"#7dd3fc"),(20,CYAN),(38,ORANGE),(24,"#7dd3fc")])
    return (f'<section style="background:{DEEP};padding:22px 18px 18px;text-align:center;">'
      f'<p style="margin:0;font-size:13px;letter-spacing:3px;color:#9fc0f5;">'+L("你的公众号 · 声波速记本")+"</p>"
      f'<p style="margin:12px 0 4px;">{bars}</p>'
      f'<p style="margin:8px 0;font-size:23px;font-weight:900;color:#ffffff;line-height:1.55;">'+L(title)+"</p>"
      f'<p style="margin:0;font-size:13px;color:#c9dbfb;">'+L(sub)+"</p></section>")
def open_block(paras):
    return f'<section style="background:{PAPER};padding:16px 20px 2px;">'+"".join(para(p) for p in paras)+"</section>"
def note_card(title,rows):
    items="".join(f'<p style="margin:0 0 8px;font-size:14px;line-height:1.75;color:#2c3a55;">'+rich("▸ "+r,BOLD)+"</p>" for r in rows)
    return (f'<section style="background:{PAPER};padding:6px 20px 12px;"><section style="background:#ffffff;border:2px solid {BLUE};border-radius:12px;padding:14px 16px;">'
      f'<p style="margin:0 0 10px;font-size:15px;font-weight:900;color:{INK};">'+L("🎙 "+title)+"</p>"+items+"</section></section>")
def record_section(no,title,paras):
    return (f'<section style="background:{PAPER};padding:10px 20px 2px;">'
      f'<p style="margin:0 0 6px;font-size:12px;font-weight:900;letter-spacing:3px;color:{ORANGE};">'+L(f"记录 0{no} / 04 · 已转写")+"</p>"
      f'<p style="margin:0 0 12px;font-size:17px;font-weight:900;color:{INK};line-height:1.55;border-bottom:3px solid {CYAN};padding-bottom:8px;">'+L(title)+"</p>"
      +"".join(para(p) for p in paras)+"</section>")
def todo_quote(text):
    return (f'<section style="background:{PAPER};padding:14px 20px;"><section style="background:{DEEP};border-radius:12px;padding:16px 14px;text-align:center;">'
      f'<p style="margin:0;font-size:17px;font-weight:900;color:#ffffff;line-height:1.8;">'+L("☑ 「"+text+"」")+"</p></section></section>")
def note_footer(lines):
    return (f'<section style="background:{PAPER};border-top:3px solid {BLUE};padding:14px 20px;">'+"".join(para(p) for p in lines)
      +f'<p style="margin:0;text-align:center;font-size:12px;color:{MUT};">'+L("● 录音中 ○ 已成稿 · 速记本合上")+"</p></section>")
def caption_anchor(caption):
    return f'<p style="margin:8px 0 12px;font-size:12px;color:{MUT};text-align:center;background:{PAPER};">'+L("速记标注："+caption)+"</p>"
def fig(src,caption):
    return figure(src,caption,caption_prefix="速记标注：",caption_style=f"font-size:12px;color:{MUT};text-align:center;")
