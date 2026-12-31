#!/usr/bin/env python3
# 骨架：报纸新闻。报头→通栏标题→电头→首字下沉导语→要点栏→居中线标题→大字引语→编者按。
# 输入 article dict：title/subtitle/date/issue/intro/highlights/sections[{heading,paras,image,caption}]/quote/ending/question
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SERIF = "font-family:'Songti SC','STSong','SimSun',serif;"
SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, GRAY, RED, PAPER = "#1a1a1a", "#6b7280", "#b91c1c", "#fdfcf8"
BOLD = f"color:{INK};font-weight:700;"

def render(a):
    H = [f'<section style="background:{PAPER};padding:28px 22px 24px;">']
    # 报头
    H.append(
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;text-align:center;letter-spacing:.3em;">'
        + L(a.get("date", "")) + L("　·　") + L(a.get("issue", "")) + "</p>"
        f'<p style="{SERIF}font-size:30px;font-weight:900;color:{INK};margin:6px 0 2px;text-align:center;letter-spacing:.18em;">'
        + L("你的公众号") + "</p>"
        f'<p style="border-top:3px solid {INK};border-bottom:1px solid {INK};height:3px;margin:8px 0 22px;"></p>')
    # 通栏标题 + 副题
    H.append(f'<p style="{SERIF}font-size:24px;line-height:1.45;font-weight:900;color:{INK};margin:0 0 10px;text-align:center;">'
             + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:14px;line-height:1.7;color:{GRAY};margin:0 0 20px;text-align:center;">'
                 + L(a["subtitle"]) + "</p>")
    # 电头 + 导语首字下沉
    intro = a["intro"]
    H.append(f'<p style="{SANS}font-size:16px;line-height:1.95;color:{INK};margin:0 0 16px;text-indent:2em;">'
             + L("本报讯　", f"color:{RED};font-weight:700;")
             + L(intro[0], f"{SERIF}font-size:30px;font-weight:900;line-height:1;")
             + rich(intro[1:], BOLD) + "</p>")
    # 要点栏
    rows = "".join(
        f'<p style="{SANS}font-size:14px;line-height:1.8;color:{INK};margin:0 0 6px;">'
        + L("▸ ", f"color:{RED};font-weight:700;") + rich(h, BOLD) + "</p>"
        for h in a.get("highlights", []))
    if rows:
        H.append(f'<section style="border-top:2px solid {INK};border-bottom:2px solid {INK};padding:12px 4px 6px;margin:0 0 24px;">'
                 f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0 0 8px;letter-spacing:.25em;">' + L("本期要点") + "</p>"
                 + rows + "</section>")
    # 正文小节：居中线标题
    for s in a["sections"]:
        H.append(f'<p style="{SERIF}font-size:17px;font-weight:800;color:{INK};margin:28px 0 14px;text-align:center;">'
                 + L("—　", f"color:{GRAY};") + L(s["heading"]) + L("　—", f"color:{GRAY};") + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:16px;line-height:1.95;color:{INK};margin:0 0 14px;text-indent:2em;">'
                     + rich(para, BOLD) + "</p>")
        if s.get("image"):
            H.append(figure(s["image"], s.get("caption"),
                            img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {INK};",
                            caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                            caption_prefix="图：", wrapper_style="margin:14px 0 18px;"))
    # 大字引语（金句）
    if a.get("quote"):
        H.append(f'<p style="{SERIF}font-size:20px;line-height:1.7;font-weight:800;color:{INK};margin:30px 12px;text-align:center;">'
                 + L("「" + a["quote"] + "」") + "</p>")
    # 编者按 + 收尾
    tail = a.get("ending", "")
    if a.get("question"):
        tail += a["question"]
    H.append(f'<section style="background:#f3f1ea;padding:14px 16px;margin:24px 0 0;">'
             f'<p style="{SANS}font-size:13px;line-height:1.85;color:#44403c;margin:0;">'
             + L("编者按　", f"font-weight:700;color:{INK};") + rich(tail, BOLD) + "</p></section>")
    H.append(f'<p style="border-top:1px solid {INK};margin:22px 0 10px;"></p>'
             f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;text-align:center;letter-spacing:.2em;">'
             + L("你的公众号 · 每日补给") + "</p></section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_newspaper.html")
    open(out, "w", encoding="utf-8").write(render(ARTICLE))
    print(out)
