#!/usr/bin/env python3
# 骨架：手账拼贴。手账页头→便签贴纸(效果速览)→正文+批注小字→勾选清单→胶带条金句→波浪分隔晚安收尾。
# 输入 article dict：date_line/weather/title/subtitle/intro/highlights(list)
#   sections[{heading,paras,note,checklist(list),image,caption}]/quote/ending/question/footnote
# 图片拍立得式白边框，图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
CREAM, BROWN, NOTE, INK, PINK, GREEN = "#fffaf0", "#92400e", "#fef3c7", "#43302b", "#db2777", "#059669"

def render(a):
    bold = f"color:{BROWN};font-weight:700;background:#fde68a;padding:0 2px;"
    H = [f'<section style="background:{CREAM};padding:0 0 28px;">']
    # 手账页头：日期+天气式小字+标题
    H.append(
        f'<section style="padding:26px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{BROWN};margin:0;letter-spacing:.2em;">'
        + L(a.get("date_line", "")) + L("　·　") + L(a.get("weather", "")) + "</p>"
        f'<p style="{SANS}font-size:21px;line-height:1.45;font-weight:800;color:{INK};margin:14px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:14px;line-height:1.8;color:#7c5a4a;margin:10px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;color:{PINK};margin:12px 0 0;letter-spacing:.3em;">'
             + L("～ ～ ～ ～ ～ ～ ～ ～") + "</p></section>")
    # 开头段
    H.append(f'<section style="padding:18px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 便签贴纸：效果速览
    if a.get("highlights"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.85;color:{INK};margin:0 0 6px;">'
            + L("✎ ", f"color:{PINK};font-weight:700;") + rich(h, bold) + "</p>"
            for h in a["highlights"])
        H.append(
            f'<section style="padding:20px 20px 0;">'
            f'<section style="background:{NOTE};padding:16px 18px 10px;margin:0 6px;">'
            f'<p style="{SANS}font-size:12px;color:{BROWN};margin:0 0 10px;letter-spacing:.25em;">'
            + L("今日速记 · 效果速览") + "</p>" + rows + "</section></section>")
    # 正文小节：标题贴纸感+段落+批注+勾选清单+拍立得图
    for i, s in enumerate(a["sections"]):
        H.append(f'<section style="padding:8px 24px 0;">'
                 f'<p style="{SANS}font-size:17px;font-weight:800;color:{BROWN};margin:28px 0 12px;">'
                 + L("▸ " + s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 14px;">'
                     + rich(para, bold) + "</p>")
        if s.get("checklist"):
            rows = "".join(
                f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0 0 4px;padding-left:14px;">'
                + L("☐ ", f"color:{GREEN};font-weight:700;") + rich(c, bold) + "</p>"
                for c in s["checklist"])
            H.append(f'<section style="background:#ffffff;padding:12px 16px;margin:4px 0 14px;">'
                     + rows + "</section>")
        if s.get("note"):
            H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{PINK};margin:0 0 14px;padding-left:36px;">'
                     + L("批注：") + rich(s["note"], bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style="max-width:92%;height:auto;display:block;margin:0 auto;border:8px solid #ffffff;",
                caption_style=f"{SANS}font-size:12px;color:{BROWN};text-align:center;",
                wrapper_style="margin:12px 0 4px;"))
        # 胶带条金句：倒数第二节后
        if a.get("quote") and i == len(a["sections"]) - 2:
            H.append(
                f'<section style="padding:30px 18px 6px;">'
                f'<section style="background:#fbcfe8;padding:16px 20px;margin:0 10px;">'
                f'<p style="{SANS}font-size:17px;line-height:1.7;font-weight:800;color:{INK};margin:0;text-align:center;">'
                + L(a["quote"]) + "</p></section></section>")
    # 页脚：波浪分隔+晚安式收尾
    H.append(f'<section style="padding:16px 24px 0;">'
             f'<p style="{SANS}font-size:13px;color:{PINK};margin:0 0 16px;letter-spacing:.3em;text-align:center;">'
             + L("～ ～ ～ ～ ～ ～ ～ ～") + "</p>"
             f'<p style="{SANS}font-size:15px;line-height:1.9;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{BROWN};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:#7c5a4a;margin:0;">'
             + L("觉得有用，点个在看，转发给今晚一起跨年的人。关注「你的公众号」，每天补给一个能上手的新工具。晚安，新年快乐。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#a1887f;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    a = dict(ARTICLE)
    a.setdefault("date_line", a.get("date", ""))
    a.setdefault("weather", "晴 · 宜折腾")
    a.setdefault("intro", a["intro"])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_journal.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
