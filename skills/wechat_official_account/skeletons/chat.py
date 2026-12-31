#!/usr/bin/env python3
# 骨架：对话聊天。顶栏→时间条→读者提问气泡（右绿）与补给仓回答气泡（左白）交替→语音条金句→结尾提问。
# sections 每节需 question 字段（读者提问），paras 为回答（长段自动拆连发气泡）；image 作为聊天发的图。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
BG, GREEN, WHITE, INK, GRAY = "#ededed", "#95ec69", "#ffffff", "#1f2937", "#9ca3af"
BOLD = "font-weight:700;color:#111827;"

def avatar(text, bg):
    return (f'<section style="flex:none;width:36px;height:36px;border-radius:6px;background:{bg};'
            f'text-align:center;line-height:36px;">'
            f'<span leaf="" style="{SANS}font-size:14px;font-weight:700;color:#ffffff;">{text}</span></section>')

def bubble_left(html):
    return (f'<section style="display:flex;margin:0 0 14px;">' + avatar("仓", "#111827")
            + f'<section style="margin-left:8px;max-width:78%;background:{WHITE};border-radius:4px 12px 12px 12px;padding:10px 13px;">'
            f'<p style="{SANS}font-size:15px;line-height:1.75;color:{INK};margin:0;">{html}</p></section></section>')

def bubble_right(html):
    return (f'<section style="display:flex;justify-content:flex-end;margin:0 0 14px;">'
            f'<section style="margin-right:8px;max-width:78%;background:{GREEN};border-radius:12px 4px 12px 12px;padding:10px 13px;">'
            f'<p style="{SANS}font-size:15px;line-height:1.75;color:{INK};margin:0;">{html}</p></section>'
            + avatar("你", "#6b7280") + "</section>")

def system_line(text):
    return (f'<p style="{SANS}font-size:12px;color:#ffffff;margin:18px 0;text-align:center;">'
            f'<span leaf="" style="background:#c9c9c9;border-radius:4px;padding:3px 10px;">{text}</span></p>')

def render(a):
    H = [f'<section style="background:{BG};padding:0 14px 22px;">']
    # 顶栏
    H.append(f'<section style="background:#f7f7f7;margin:0 -14px 16px;padding:14px 16px;border-bottom:1px solid #dcdcdc;">'
             f'<p style="{SANS}font-size:16px;font-weight:700;color:{INK};margin:0;text-align:center;">'
             + L("你的公众号") + "</p>"
             f'<p style="{SANS}font-size:12px;color:{GRAY};margin:2px 0 0;text-align:center;">'
             + L(a.get("subtitle", "对方正在输入…")) + "</p></section>")
    H.append(system_line(a.get("date", "今天")))
    # 开场：读者抛痛点，补给仓接标题
    H.append(bubble_right(rich(a["intro"], BOLD)))
    H.append(bubble_left(L("先说结论：", "font-weight:700;") + rich(a["title"], BOLD)))
    if a.get("highlights"):
        H.append(bubble_left(L("划重点，一共这几条：")))
        for h in a["highlights"]:
            H.append(bubble_left(rich(h, BOLD)))
    # 每节一问一答
    for s in a["sections"]:
        H.append(bubble_right(rich(s.get("question", s["heading"]), BOLD)))
        H.append(bubble_left(rich(s["heading"], BOLD)))
        for para in s["paras"]:
            H.append(bubble_left(rich(para, BOLD)))
        if s.get("image"):
            # 图上文下：图注小字在图片正下方（同一列内，不再单独发气泡）
            H.append(f'<section style="display:flex;margin:0 0 14px;">' + avatar("仓", "#111827")
                     + f'<section style="margin-left:8px;max-width:82%;">'
                     + figure(s["image"], s.get("caption"),
                              img_style="max-width:100%;height:auto;display:block;border-radius:10px;",
                              caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:left;",
                              wrapper_style="margin:0;")
                     + "</section></section>")
    # 语音条金句
    if a.get("quote"):
        H.append(f'<section style="display:flex;margin:6px 0 14px;">' + avatar("仓", "#111827")
                 + f'<section style="margin-left:8px;background:{WHITE};border-radius:4px 12px 12px 12px;padding:10px 14px;">'
                 f'<p style="{SANS}font-size:15px;line-height:1.6;color:{INK};margin:0;">'
                 + L(")))　", "color:#07c160;font-weight:700;") + rich(a["quote"], BOLD)
                 + L("　12″", f"color:{GRAY};font-size:13px;") + "</p></section></section>")
    if a.get("ending"):
        H.append(bubble_left(rich(a["ending"], BOLD)))
    if a.get("question"):
        H.append(bubble_left(rich(a["question"], BOLD)))
    H.append(system_line("关注「你的公众号」，明天继续聊"))
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_chat.html")
    open(out, "w", encoding="utf-8").write(render(ARTICLE))
    print(out)
