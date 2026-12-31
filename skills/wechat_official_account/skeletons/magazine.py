#!/usr/bin/env python3
# 骨架：杂志特稿。全宽色块刊头→超大标题左对齐→署名行→大字引言→窄栏正文→拉引大字金句→小字注释。
# 输入 article dict：kicker/issue/title_lines(list)/subtitle/byline/lead/highlights(list)
#   sections[{heading,paras,image,caption}]/quote/ending/question/footnote
# 装饰几乎为零，靠字号对比与大留白；点缀色二选一（默认深红，可传 accent 覆盖）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SERIF = "font-family:'Songti SC','STSong','SimSun',serif;"
SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, GRAY, ACCENT = "#111111", "#8a8a8a", "#8c1d18"

def render(a):
    accent = a.get("accent", ACCENT)
    bold = f"color:{INK};font-weight:700;"
    H = ['<section style="background:#ffffff;padding:0 0 30px;">']
    # 全宽色块刊头
    H.append(
        f'<section style="background:{INK};padding:16px 26px;">'
        f'<p style="{SANS}font-size:12px;color:#ffffff;margin:0;letter-spacing:.35em;">'
        + L(a.get("kicker", "你的公众号")) + "</p>"
        f'<p style="{SANS}font-size:11px;color:#bdbdbd;margin:5px 0 0;letter-spacing:.2em;">'
        + L(a.get("issue", "")) + "</p></section>")
    # 超大标题左对齐，分行断句
    title_html = "".join(
        f'<p style="{SERIF}font-size:29px;line-height:1.35;font-weight:900;color:{INK};margin:0;">'
        + L(line) + "</p>" for line in a["title_lines"])
    H.append(f'<section style="padding:38px 26px 0;">' + title_html)
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.8;color:#555555;margin:18px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    # 署名行
    H.append(f'<p style="{SANS}font-size:12px;color:{GRAY};margin:22px 0 0;letter-spacing:.15em;">'
             + L(a.get("byline", "文 / 你的公众号")) + "</p>"
             f'<p style="border-top:2px solid {accent};width:44px;margin:14px 0 0;"></p></section>')
    # 首段大字引言
    H.append(f'<section style="padding:30px 26px 0;">'
             f'<p style="{SERIF}font-size:18px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["lead"], bold) + "</p>")
    # 效果速览：极简线条清单
    if a.get("highlights"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.8;color:#333333;margin:0;padding:9px 0;border-bottom:1px solid #e5e5e5;">'
            + L("—　", f"color:{accent};font-weight:700;") + rich(h, bold) + "</p>"
            for h in a["highlights"])
        H.append(f'<section style="margin:26px 0 0;">'
                 f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;letter-spacing:.3em;">'
                 + L("效果速览") + "</p>" + rows + "</section>")
    H.append("</section>")
    # 正文：窄栏感（左右大边距），小标题仅加粗+上边距
    for i, s in enumerate(a["sections"]):
        H.append(f'<section style="padding:6px 30px 0;">'
                 f'<p style="{SANS}font-size:17px;font-weight:800;color:{INK};margin:34px 0 14px;">'
                 + L(s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:16px;line-height:2.0;color:#2b2b2b;margin:0 0 16px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            # 图上文下：图注小字紧贴图片正下方（右对齐）
            H.append(figure(s["image"], s.get("caption"),
                            caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:right;padding:0 26px;",
                            wrapper_style="margin:14px 0 6px;"))
        # 拉引大字金句：放在倒数第二节之后，前后大留白
        if a.get("quote") and i == len(a["sections"]) - 2:
            H.append(f'<section style="padding:44px 34px;">'
                     f'<p style="{SERIF}font-size:26px;line-height:1.6;font-weight:900;color:{INK};margin:0;text-align:center;">'
                     + L(a["quote"]) + "</p>"
                     f'<p style="border-top:2px solid {accent};width:36px;margin:20px auto 0;"></p></section>')
    # 结尾 + 互动
    tail = a.get("ending", "")
    H.append(f'<section style="padding:10px 30px 0;">'
             f'<p style="{SANS}font-size:16px;line-height:2.0;color:#2b2b2b;margin:0 0 16px;">'
             + rich(tail, bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SERIF}font-size:17px;line-height:1.8;font-weight:700;color:{INK};margin:24px 0 0;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:#555555;margin:20px 0 0;">'
             + L("觉得有用，点个在看，转发给今晚一起跨年的人。关注「你的公众号」，每天补给一个能上手的新工具。")
             + "</p></section>")
    # 文末小字注释与来源
    if a.get("footnote"):
        H.append(f'<section style="padding:30px 30px 0;">'
                 f'<p style="border-top:1px solid #dddddd;margin:0 0 12px;"></p>'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:{GRAY};margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    a = dict(ARTICLE)
    a.setdefault("title_lines", [a["title"]])
    a.setdefault("lead", a["intro"])
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_magazine.html")
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
