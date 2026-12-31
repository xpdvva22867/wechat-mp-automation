#!/usr/bin/env python3
# 骨架：登机牌（2026-12-28 第三批新增，已实现）。
# 航班牌头（出发地→目的地大字机场码式）→登机信息栏（登机口/座位/登机时间=效果速览）
# →安检/候机/登机逐节（状态章：已值机/安检中/正在登机）→行李额与违禁品（局限）
# →撕票存根金句（虚线撕口+条码）→落地广播式互动收尾。航班号/座位只作版式装饰，不冒充真实票据。
# 输入 article dict：date/title/subtitle/intro/from_code/to_code/highlights[]/
#   sections[{status,heading,paras,image,caption}]/warning/quote/ending/question/footnote。
# 图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, BLUE, SKY, GRAY, PAPER, LINE = "#17233b", "#1450b4", "#e8f0fc", "#8a93a6", "#fbfcfe", "#d7e0f0"

def render(a):
    bold = f"color:{BLUE};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 航班牌头：出发地 → 目的地
    H.append(
        f'<section style="padding:24px 24px 0;">'
        f'<p style="{SANS}font-size:11px;color:{GRAY};margin:0;letter-spacing:.3em;">'
        + L("你的公众号航空　·　登机牌", f"color:{BLUE};font-weight:800;") + L("　" + a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:30px;line-height:1.3;font-weight:900;color:{INK};margin:14px 0 0;letter-spacing:.04em;">'
        + L(a.get("from_code", "旧习惯")) + L("  ✈  ", f"color:{BLUE};") + L(a.get("to_code", "新工具")) + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.45;font-weight:900;color:{INK};margin:12px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:8px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append("</section>")
    # 开场：痛点（赶飞机式焦虑）
    H.append(f'<section style="padding:18px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 登机信息栏：效果速览
    if a.get("highlights"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L(k + "　", f"color:{BLUE};font-weight:900;") + rich(h, bold) + "</p>"
            for k, h in zip(["登机口", "座位号", "登机时间", "行李额"], a["highlights"]))
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<section style="border:1px solid {LINE};border-radius:12px;padding:14px 16px;background:{SKY};">'
            f'<p style="{SANS}font-size:12px;color:{BLUE};margin:0 0 6px;letter-spacing:.25em;font-weight:900;">'
            + L("登机信息 · 请提前到场") + "</p>" + rows + "</section></section>")
    # 逐节：安检/候机/登机状态章
    for s in a["sections"]:
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<p style="{SANS}font-size:12px;color:{BLUE};margin:28px 0 0;letter-spacing:.2em;font-weight:900;">'
            + L("［" + s.get("status", "正在登机") + "］") + "</p>"
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:4px 0 12px;">'
            + L(s["heading"]) + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};border-radius:10px;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="舷窗外：",
                wrapper_style="margin:10px 24px 4px;"))
    # 行李额与违禁品：局限
    if a.get("warning"):
        H.append(
            f'<section style="padding:26px 24px 0;">'
            f'<section style="border:1px solid {LINE};border-radius:12px;padding:14px 16px;background:#ffffff;">'
            f'<p style="{SANS}font-size:12px;color:{BLUE};margin:0 0 6px;letter-spacing:.25em;font-weight:900;">'
            + L("行李额与违禁品清单") + "</p>"
            f'<p style="{SANS}font-size:14px;line-height:1.85;color:{INK};margin:0;">'
            + rich(a["warning"], bold) + "</p></section></section>")
    # 撕票存根金句：虚线撕口 + 条码
    if a.get("quote"):
        H.append(
            f'<section style="padding:30px 24px 0;">'
            f'<p style="margin:0 0 16px;border-top:2px dashed {GRAY};font-size:0;line-height:0;">' + L("　") + "</p>"
            f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;letter-spacing:.3em;">' + L("乘客存根 · 请妥善保管") + "</p>"
            f'<p style="{SANS}font-size:19px;line-height:1.7;font-weight:800;color:{INK};margin:8px 0 0;">'
            + L(a["quote"]) + "</p>"
            f'<p style="{SANS}font-size:16px;color:{INK};margin:12px 0 0;letter-spacing:.15em;">'
            + L("▮▮▯▮▯▯▮▮▯▮▯▮▮▯▯▮") + "</p></section>")
    # 落地广播式收尾
    H.append(f'<section style="padding:24px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{BLUE};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("本次航班已抵达：觉得有用，点个在看，转发给同航班的朋友。关注「你的公众号」，下一班明天起飞。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b0b8c8;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    import copy
    a = copy.deepcopy(ARTICLE)
    a["from_code"] = "旧笔记本"; a["to_code"] = "本地大模型"
    for s, st in zip(a["sections"], ["已值机", "安检中", "正在登机"]):
        s["status"] = st
    a["warning"] = "样张演示：**超重与违禁品写在这里**，正式文章必须真实。"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_boarding.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
