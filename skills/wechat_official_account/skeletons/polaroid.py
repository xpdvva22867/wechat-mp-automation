#!/usr/bin/env python3
# 骨架：拍立得影展（2026-12-28 按主题开发，AI整理相册篇首用）。
# 整篇是一面拍立得照片墙：胶片孔牌头 → 痛点开场 → 展品清单（效果速览）
# → 每节一张白边拍立得卡（胶带条+编号展签+判断句标题）→ 金句拍立得
# → 撤展留言互动收尾。配拍立得拼贴风图片，图注带「展签」前缀，图上文下。
# 输入 article dict：date/title/subtitle/intro/preview[]/sections[{no,tag,heading,paras,image,caption}]
#   /quote/ending/question/footnote。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, PAPER, CARD, TAPE, RED, GRAY = "#3a3226", "#f7f1e5", "#ffffff", "#f2c94c", "#c0392b", "#8a7f6a"
LINE = "#e6dcc8"

def render(a):
    bold = f"color:{RED};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 胶片孔牌头
    holes = "".join(L("▭ ", "color:#cbbfa5;font-size:11px;") for _ in range(14))
    H.append(
        f'<section style="padding:18px 24px 0;text-align:center;">'
        f'<p style="{SANS}margin:0;letter-spacing:.15em;">{holes}</p>'
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:12px 0 0;letter-spacing:.3em;font-weight:800;">'
        + L("你的公众号 · 年度影展") + "</p>"
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:6px 0 0;letter-spacing:.2em;">'
        + L(a.get("date", "")) + "</p></section>")
    # 标题拍立得
    H.append(
        f'<section style="padding:16px 24px 0;"><section style="background:{CARD};'
        f'border:1px solid {LINE};padding:26px 22px 34px;text-align:center;">'
        f'<p style="{SANS}font-size:12px;margin:0 0 14px;">'
        + L("　", f"background:{TAPE};padding:3px 34px;") + "</p>"
        f'<p style="{SANS}font-size:23px;line-height:1.55;font-weight:900;color:{INK};margin:0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:12px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append("</section></section>")
    # 痛点
    H.append(
        f'<section style="padding:20px 24px 0;">'
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
        + rich(a["intro"], bold) + "</p></section>")
    # 展品清单：效果速览
    if a.get("preview"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L("▣ ", f"color:{RED};font-weight:900;") + rich(r, bold) + "</p>"
            for r in a["preview"])
        H.append(
            f'<section style="padding:16px 24px 0;"><section style="background:{CARD};'
            f'border:1px dashed {LINE};padding:14px 16px;">'
            f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0 0 8px;letter-spacing:.25em;font-weight:800;">'
            + L("展品清单 · 今晚能挑出什么") + f"</p>{rows}</section></section>")
    # 拍立得逐节
    for s in a["sections"]:
        paras = "".join(
            f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 12px;">'
            + rich(p, bold) + "</p>" for p in s["paras"])
        H.append(
            f'<section style="padding:24px 24px 0;">'
            f'<p style="{SANS}font-size:12px;margin:0 0 10px;">'
            + L(s["no"], f"color:#ffffff;background:{INK};font-weight:900;"
                "padding:4px 12px;letter-spacing:.15em;")
            + L("　" + s.get("tag", ""), f"color:{GRAY};font-size:12px;") + "</p>"
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:0 0 10px;">'
            + L(s["heading"]) + "</p>" + paras + "</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style="max-width:100%;height:auto;display:block;margin:0 auto;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="展签：",
                wrapper_style=f"margin:6px 24px 2px;background:{CARD};border:1px solid {LINE};padding:10px 10px 12px;"))
    # 金句拍立得
    if a.get("quote"):
        H.append(
            f'<section style="padding:26px 24px 0;"><section style="background:{CARD};'
            f'border:1px solid {LINE};padding:22px 20px 30px;text-align:center;">'
            f'<p style="{SANS}font-size:12px;margin:0 0 14px;">'
            + L("　", f"background:{TAPE};padding:3px 34px;") + "</p>"
            f'<p style="{SANS}font-size:18px;line-height:1.75;font-weight:800;color:{INK};margin:0;">'
            + L(a["quote"]) + "</p></section></section>")
    # 撤展留言
    H.append(
        f'<section style="padding:22px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{RED};margin:0 0 12px;letter-spacing:.25em;font-weight:900;">'
        + L("撤展留言 · 零点前发出去") + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
        + rich(a["ending"], bold) + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{RED};margin:0 0 14px;">'
        + L(a["question"]) + "</p>"
        f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
        + L("觉得有用，点个在看，转发给今晚还在翻相册的那个朋友。关注「你的公众号」，明年见。")
        + "</p></section>")
    if a.get("footnote"):
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b3a888;margin:0;">'
            + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)
