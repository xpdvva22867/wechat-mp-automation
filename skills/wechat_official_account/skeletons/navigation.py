#!/usr/bin/env python3
# 骨架：地图导航（2026-12-28 第三批新增，已实现）。
# 导航顶栏（目的地+预计到达）→路线总览卡（全程/途经点=效果速览）→转向指令逐节
# （前方路口左转式指令条+剩余距离）→路况播报（拥堵/施工=局限与坑）→已到达金句
# （目的地在右侧）→重新规划路线式互动收尾。距离/时间只作版式隐喻，不编造真实耗时承诺。
# 输入 article dict：date/title/subtitle/intro/destination/highlights[]/
#   sections[{turn,remain,heading,paras,image,caption}]/warning/quote/ending/question/footnote。
# 图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, GREEN, AMBER, GRAY, PAPER, MINT, LINE = "#1d2b22", "#0f9d58", "#d97706", "#8a948c", "#fbfdfb", "#e7f5ec", "#d8e6dc"

def render(a):
    bold = f"color:{GREEN};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 导航顶栏：目的地 + 预计到达
    H.append(
        f'<section style="background:{GREEN};padding:22px 24px 18px;">'
        f'<p style="{SANS}font-size:12px;color:#d8f3e2;margin:0;letter-spacing:.2em;">'
        + L("你的公众号导航　·　" + a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:13px;color:#d8f3e2;margin:12px 0 0;">' + L("目的地") + "</p>"
        f'<p style="{SANS}font-size:24px;line-height:1.4;font-weight:900;color:#ffffff;margin:2px 0 0;">'
        + L(a.get("destination", a["title"])) + "</p>"
        f'<p style="{SANS}font-size:13px;line-height:1.8;color:#eafff1;margin:8px 0 0;">'
        + L(a["title"]) + "</p></section>")
    if a.get("subtitle"):
        H.append(f'<section style="padding:16px 24px 0;">'
                 f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:0;">'
                 + rich(a["subtitle"], bold) + "</p></section>")
    # 开场：痛点（绕路/堵车）
    H.append(f'<section style="padding:16px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 路线总览卡：效果速览
    if a.get("highlights"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L("● ", f"color:{GREEN};font-weight:900;") + rich(h, bold) + "</p>"
            for h in a["highlights"])
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<section style="border:1px solid {LINE};border-radius:12px;padding:14px 16px;background:{MINT};">'
            f'<p style="{SANS}font-size:12px;color:{GREEN};margin:0 0 6px;letter-spacing:.25em;font-weight:900;">'
            + L("路线总览 · 已为你避开拥堵") + "</p>" + rows + "</section></section>")
    # 转向指令逐节：指令条 + 剩余距离
    for s in a["sections"]:
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<section style="background:{INK};border-radius:10px;padding:10px 14px;margin:28px 0 12px;">'
            f'<p style="{SANS}font-size:15px;line-height:1.6;font-weight:800;color:#ffffff;margin:0;">'
            + L(s.get("turn", "前方路口直行") + "　", f"color:#7ee2a8;")
            + L(s["heading"]) + "</p>"
            f'<p style="{SANS}font-size:12px;color:#b9c6bc;margin:4px 0 0;">'
            + L("剩余路程：" + s.get("remain", "即将到达")) + "</p></section>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};border-radius:10px;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="路口实景：",
                wrapper_style="margin:10px 24px 4px;"))
    # 路况播报：局限与坑
    if a.get("warning"):
        H.append(
            f'<section style="padding:26px 24px 0;">'
            f'<section style="border:1px solid #f0dcbb;border-radius:12px;padding:14px 16px;background:#fdf6e7;">'
            f'<p style="{SANS}font-size:12px;color:{AMBER};margin:0 0 6px;letter-spacing:.25em;font-weight:900;">'
            + L("路况播报 · 前方施工请绕行") + "</p>"
            f'<p style="{SANS}font-size:14px;line-height:1.85;color:{INK};margin:0;">'
            + rich(a["warning"], f"color:{AMBER};font-weight:700;") + "</p></section></section>")
    # 已到达金句
    if a.get("quote"):
        H.append(
            f'<section style="padding:30px 24px 0;text-align:center;">'
            f'<p style="{SANS}font-size:12px;color:{GREEN};margin:0;letter-spacing:.3em;font-weight:900;">'
            + L("已到达目的地 · 在你右侧") + "</p>"
            f'<p style="{SANS}font-size:19px;line-height:1.7;font-weight:800;color:{INK};margin:10px 0 0;">'
            + L(a["quote"]) + "</p></section>")
    # 重新规划路线式收尾
    H.append(f'<section style="padding:24px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{GREEN};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("觉得这条路线好走，点个在看，转发给还在绕路的朋友。关注「你的公众号」，明天为你重新规划路线。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b3bcb4;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    import copy
    a = copy.deepcopy(ARTICLE)
    a["destination"] = "旧笔记本跑起本地大模型"
    for s, t, r in zip(a["sections"],
                       ["前方路口左转", "沿当前道路直行", "靠右行驶，即将到达"],
                       ["还剩两步", "还剩一步", "目的地在右侧"]):
        s["turn"] = t; s["remain"] = r
    a["warning"] = "样张演示：**拥堵与施工路段写在这里**，正式文章必须真实。"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_navigation.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
