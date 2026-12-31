#!/usr/bin/env python3
# 骨架：问答访谈。访谈头→本期聊什么→Q大字提问/A回答交替→追问小字→大引号金句→下期征集收尾。
# 输入 article dict：kicker/date/title/subtitle/intro/highlights(list)
#   sections[{question,paras,note(追问),image,caption}]/quote/ending/question/footnote
# 无真实受访者时须在访谈头标明自问自答体（硬边界：不虚构原话）。图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
PURPLE, INK, GRAY, LILAC = "#6d28d9", "#2b2b33", "#8a8a94", "#f3efff"

def render(a):
    bold = f"color:{PURPLE};font-weight:700;"
    H = [f'<section style="background:#ffffff;padding:0 0 28px;">']
    # 访谈头：栏目小字+标题+一句话背景
    H.append(
        f'<section style="padding:28px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{PURPLE};margin:0;letter-spacing:.25em;font-weight:700;">'
        + L(a.get("kicker", "你的公众号 · 自问自答")) + L("　") + L(a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.45;font-weight:800;color:{INK};margin:14px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:14px;line-height:1.8;color:{GRAY};margin:10px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append(f'<p style="margin:18px 0 0;border-top:3px solid {PURPLE};font-size:0;line-height:0;">'
             + L("　") + "</p></section>")
    # 开头段（砸痛点）
    H.append(f'<section style="padding:18px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 本期聊什么：效果速览
    if a.get("highlights"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.85;color:{INK};margin:0 0 6px;">'
            + L("— ", f"color:{PURPLE};font-weight:700;") + rich(h, bold) + "</p>"
            for h in a["highlights"])
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<section style="background:{LILAC};padding:16px 18px 10px;">'
            f'<p style="{SANS}font-size:12px;color:{PURPLE};margin:0 0 10px;letter-spacing:.25em;font-weight:700;">'
            + L("本期聊什么 · 效果速览") + "</p>" + rows + "</section></section>")
    # Q/A 交替推进
    for i, s in enumerate(a["sections"]):
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{PURPLE};margin:30px 0 12px;">'
            + L("Q：", "font-size:20px;") + L(s["question"]) + "</p>")
        for j, para in enumerate(s["paras"]):
            prefix = L("A：", f"color:{INK};font-weight:800;") if j == 0 else ""
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + prefix + rich(para, bold) + "</p>")
        if s.get("note"):
            H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:0 0 14px;padding-left:28px;">'
                     + L("追问一句：") + rich(s["note"], bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="（示意图）",
                wrapper_style="margin:10px 24px 4px;"))
        # 大引号金句：倒数第二节后
        if a.get("quote") and i == len(a["sections"]) - 2:
            H.append(
                f'<section style="padding:34px 24px 4px;">'
                f'<p style="{SANS}font-size:44px;line-height:1;color:{PURPLE};margin:0;font-weight:900;">'
                + L("“") + "</p>"
                f'<p style="{SANS}font-size:19px;line-height:1.7;font-weight:800;color:{INK};margin:2px 0 0;padding-left:8px;">'
                + L(a["quote"]) + "</p></section>")
    # 结尾：下期征集+互动
    H.append(f'<section style="padding:20px 24px 0;">'
             f'<p style="margin:0 0 18px;border-top:1px solid #e5e0f5;font-size:0;line-height:0;">'
             + L("　") + "</p>"
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{PURPLE};margin:0 0 14px;">'
                 + L("下期想问什么，先在评论区点题：") + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("觉得有用，点个在看，转发给任务栏挤满小工具的朋友。关注「你的公众号」，每天补给一个能上手的新工具。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b0b0ba;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    a = dict(ARTICLE)
    a["kicker"] = "你的公众号 · 自问自答"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_interview.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
