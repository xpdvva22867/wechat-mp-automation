#!/usr/bin/env python3
# 骨架：药品说明书（2026-12-28 新增创意骨架）。
# 说明书头→症状自述→规格速览表→【适应症/成分与药理作用/用法用量/不良反应与禁忌】
# 方括号章节→红边警示框→处方笺盖章金句→批准文号页脚。
# 输入 article dict：date/title/subtitle/intro/specs(list of [键,值])/
#   sections[{label,heading,paras,image,caption}]/warning/quote/ending/question/footnote
# 玩笑只停留在载体隐喻，不写疗效承诺；警示框内容必须真实。图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
GREEN, RED, INK, GRAY, PAPER, MINT = "#15803d", "#b91c1c", "#26262b", "#8a8a94", "#fcfcf7", "#eaf6ee"

def render(a):
    bold = f"color:{GREEN};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 说明书头：绿十字 + 仔细阅读小字 + 药品名式标题 + 规格行
    H.append(
        f'<section style="padding:26px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;line-height:1.7;">'
        + L("✚ ", f"color:{GREEN};font-size:16px;font-weight:900;")
        + L("请仔细阅读说明书，并在极客指导下使用", "letter-spacing:.08em;")
        + L("　") + L(a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.45;font-weight:900;color:{INK};margin:14px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:8px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append(f'<p style="margin:16px 0 0;border-top:2px solid {INK};font-size:0;line-height:0;">'
             + L("　") + "</p></section>")
    # 症状自述：开头砸痛点
    H.append(f'<section style="padding:18px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 规格速览表：键值两栏（效果速览）
    if a.get("specs"):
        rows = "".join(
            f'<p style="{SANS}font-size:13px;line-height:1.9;color:{INK};margin:0;'
            f'border-bottom:1px solid #e3e8e0;padding:4px 0;">'
            + L(k + "　", f"color:{GREEN};font-weight:800;") + rich(v, bold) + "</p>"
            for k, v in a["specs"])
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<section style="border:1px solid {INK};padding:12px 16px 8px;background:#ffffff;">'
            f'<p style="{SANS}font-size:12px;color:{GREEN};margin:0 0 6px;letter-spacing:.25em;font-weight:800;">'
            + L("规格速览") + "</p>" + rows + "</section></section>")
    # 方括号章节逐节推进
    for i, s in enumerate(a["sections"]):
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<p style="{SANS}font-size:16px;line-height:1.6;font-weight:800;color:{INK};'
            f'background:{MINT};margin:28px 0 12px;padding:6px 10px;">'
            + L("【" + s["label"] + "】", f"color:{GREEN};") + L(s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style="max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid #d8ddd4;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="附图：",
                wrapper_style="margin:10px 24px 4px;"))
    # 红边警示框：局限与合规红线，必须真实
    if a.get("warning"):
        H.append(
            f'<section style="padding:24px 24px 0;">'
            f'<section style="border:2px solid {RED};padding:14px 16px;background:#fdf3f3;">'
            f'<p style="{SANS}font-size:13px;line-height:1.85;color:{RED};margin:0;">'
            + L("⚠ 警示　", "font-weight:900;") + rich(a["warning"],
              f"color:{RED};font-weight:800;") + "</p></section></section>")
    # 处方笺盖章金句
    if a.get("quote"):
        H.append(
            f'<section style="padding:30px 24px 0;">'
            f'<p style="margin:0 0 16px;border-top:1px dashed #c9cec4;font-size:0;line-height:0;">'
            + L("　") + "</p>"
            f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;letter-spacing:.25em;">'
            + L("处方笺 · 医嘱") + "</p>"
            f'<p style="{SANS}font-size:19px;line-height:1.7;font-weight:800;color:{INK};margin:8px 0 0;">'
            + L(a["quote"])
            + L("　［已核实］", f"color:{RED};font-size:13px;font-weight:800;") + "</p></section>")
    # 结尾互动
    H.append(f'<section style="padding:22px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{GREEN};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("觉得有用，点个在看，转发给家里广告过敏的朋友。关注「你的公众号」，每天补给一个能上手的新工具。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b0b0ba;margin:0;">'
                 + L("批准文号：你的公众号自制 · ") + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    a = dict(ARTICLE)
    a.setdefault("specs", [["成分", "开源软件，**完全免费**"], ["规格", "一台常开设备"],
                           ["贮藏", "放在家里网络里，**断网照常**"]])
    for s, lab in zip(a["sections"], ["适应症", "成分与药理作用", "用法用量", "不良反应与禁忌"]):
        s["label"] = lab
    a["warning"] = "本品不是万能药，**局限写在正文里**，装之前先看清。"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_leaflet.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
