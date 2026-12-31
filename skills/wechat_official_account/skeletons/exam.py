#!/usr/bin/env python3
# 骨架：考试试卷（2026-12-28 第三批新增，已实现）。
# 卷头（科目/满分/考试时间/姓名栏）→考生须知（痛点+规则）→一、选择题（效果速览，选项式）
# →二、填空题/三、简答题逐节（题号+分值+答题区横线）→附加题（局限/易错点，红笔批注）
# →参考答案式金句（红笔圈）→交卷铃式互动收尾。分数只作版式隐喻，不编造测评得分。
# 输入 article dict：date/title/subtitle/intro/highlights[]/sections[{label,score,heading,paras,image,caption}]
#   /warning/quote/ending/question/footnote。图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
SERIF = "font-family:'Songti SC','SimSun',serif;"
INK, RED, GRAY, PAPER, LINE = "#23262b", "#c0272d", "#8a8f98", "#fdfdf8", "#d9dce2"
OPTS = ["A", "B", "C", "D", "E"]

def render(a):
    bold = f"color:{RED};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 卷头：密封线 + 科目大字 + 满分/时间/姓名栏
    H.append(
        f'<section style="padding:24px 24px 0;">'
        f'<p style="{SANS}font-size:11px;color:{GRAY};margin:0;letter-spacing:.3em;">'
        + L("密封线内不要答题　·　你的公众号命题组") + "</p>"
        f'<p style="margin:8px 0 0;border-top:2px dashed {GRAY};font-size:0;line-height:0;">' + L("　") + "</p>"
        f'<p style="{SERIF}font-size:23px;line-height:1.45;font-weight:900;color:{INK};margin:18px 0 0;text-align:center;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:8px 0 0;text-align:center;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append(
        f'<p style="{SANS}font-size:12px;line-height:1.9;color:{INK};margin:14px 0 0;border-top:1px solid {INK};border-bottom:1px solid {INK};padding:6px 0;text-align:center;">'
        + L("满分一百分　·　考试时间：读完为止　·　姓名：＿＿＿＿　·　" + a.get("date", ""))
        + "</p></section>")
    # 考生须知：开头砸痛点
    H.append(
        f'<section style="padding:20px 24px 0;">'
        f'<p style="{SERIF}font-size:16px;font-weight:900;color:{INK};margin:0 0 8px;">' + L("考生须知") + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
        + rich(a["intro"], bold) + "</p></section>")
    # 一、选择题：效果速览做成选项
    if a.get("highlights"):
        opts = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0 0 6px;">'
            + L(OPTS[i] + "．", f"color:{RED};font-weight:900;") + rich(h, bold) + "</p>"
            for i, h in enumerate(a["highlights"]))
        H.append(
            f'<section style="padding:24px 24px 0;">'
            f'<p style="{SERIF}font-size:16px;font-weight:900;color:{INK};margin:0 0 10px;">'
            + L("一、选择题", f"color:{RED};") + L("（下列说法，全部成立）") + "</p>"
            + opts + "</section>")
    # 二/三/四…逐节：题型 + 分值 + 答题区
    numerals = ["二", "三", "四", "五", "六"]
    for i, s in enumerate(a["sections"]):
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<p style="{SERIF}font-size:16px;line-height:1.6;font-weight:900;color:{INK};margin:28px 0 4px;">'
            + L(numerals[i] + "、" + s.get("label", "简答题"), f"color:{RED};")
            + L("（" + s.get("score", "每题十分") + "）") + "</p>"
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:0 0 12px;">'
            + L(s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;border-bottom:1px solid {LINE};padding-bottom:10px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="图示：",
                wrapper_style="margin:10px 24px 4px;"))
    # 附加题：局限与易错点，红笔批注
    if a.get("warning"):
        H.append(
            f'<section style="padding:26px 24px 0;">'
            f'<p style="{SERIF}font-size:16px;font-weight:900;color:{RED};margin:0 0 8px;">'
            + L("附加题（易错点，答错不扣分，装错扣分）") + "</p>"
            f'<p style="{SANS}font-size:14px;line-height:1.85;color:{INK};margin:0;border-left:3px solid {RED};padding-left:12px;">'
            + rich(a["warning"], bold) + "</p></section>")
    # 参考答案式金句：红笔圈
    if a.get("quote"):
        H.append(
            f'<section style="padding:30px 24px 0;text-align:center;">'
            f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;letter-spacing:.3em;">' + L("参考答案") + "</p>"
            f'<p style="{SERIF}font-size:19px;line-height:1.7;font-weight:900;color:{INK};margin:10px 0 0;">'
            + L("「" + a["quote"] + "」", f"color:{RED};") + "</p></section>")
    # 交卷铃式收尾
    H.append(f'<section style="padding:24px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{RED};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("交卷前检查一遍：觉得有用，点个在看，转发给同考场的朋友。关注「你的公众号」，下一场考试明天开考。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b0b4bc;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    import copy
    a = copy.deepcopy(ARTICLE)
    for s, lab, sc in zip(a["sections"], ["填空题", "简答题", "论述题"], ["每空五分", "每题十五分", "本题二十分"]):
        s["label"] = lab; s["score"] = sc
    a["warning"] = "样张演示：**局限与易错点写在这里**，正式文章必须真实。"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_exam.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
