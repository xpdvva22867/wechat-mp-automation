#!/usr/bin/env python3
# 骨架：跨年倒计时（2026-12-28 按主题开发，AI跨年海报篇首用）。
# 整篇是一张跨年夜倒计时明信片：夜空牌头（大字倒计时+烟花符号）→ 23:59 前的焦虑（痛点）
# → 许愿清单（效果速览）→ 时刻逐节推进（21:00/22:00/23:00/23:59 时间牌+正文）
# → 烟花金句（深夜空卡）→ 零点钟声互动收尾。配霓虹灯牌风图片。
# 输入 article dict：date/title/subtitle/intro/preview[]/sections[{time,heading,paras,image,caption}]
#   /quote/ending/question/footnote。图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, NIGHT, GOLD, PINK, GRAY = "#2b2440", "#191233", "#f5b942", "#ff5d8f", "#7a7390"
BG, CARD, LINE = "#f6f2fb", "#ffffff", "#e2d9f2"

def render(a):
    bold = "color:#c2185b;font-weight:700;"
    H = [f'<section style="background:{BG};padding:0 0 28px;">']
    # 夜空牌头
    H.append(
        f'<section style="background:{NIGHT};padding:24px 24px 22px;text-align:center;">'
        f'<p style="{SANS}font-size:12px;color:{GOLD};margin:0;letter-spacing:.3em;font-weight:800;">'
        + L("✦ 你的公众号 · 跨年夜 ✦") + "</p>"
        f'<p style="{SANS}font-size:34px;color:#ffffff;margin:12px 0 0;font-weight:900;letter-spacing:.08em;">'
        + L(a.get("clock", "23:59")) + "</p>"
        f'<p style="{SANS}font-size:12px;color:#b9aede;margin:6px 0 0;letter-spacing:.2em;">'
        + L(a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.5;font-weight:900;color:#ffffff;margin:16px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:#cfc6ea;margin:10px 0 0;">'
                 + rich(a["subtitle"], f"color:{GOLD};font-weight:700;") + "</p>")
    H.append("</section>")
    # 痛点
    H.append(
        f'<section style="padding:20px 24px 0;">'
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
        + rich(a["intro"], bold) + "</p></section>")
    # 许愿清单：效果速览
    if a.get("preview"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L("✦ ", f"color:{PINK};font-weight:900;") + rich(r, bold) + "</p>"
            for r in a["preview"])
        H.append(
            f'<section style="padding:16px 24px 0;"><section style="background:{CARD};'
            f'border:1px solid {LINE};border-radius:12px;padding:14px 16px;">'
            f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0 0 8px;letter-spacing:.25em;font-weight:800;">'
            + L("许愿清单 · 今晚能拿到什么") + f"</p>{rows}</section></section>")
    # 时刻逐节
    for s in a["sections"]:
        paras = "".join(
            f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 12px;">'
            + rich(p, bold) + "</p>" for p in s["paras"])
        H.append(
            f'<section style="padding:22px 24px 0;">'
            f'<p style="{SANS}font-size:13px;margin:0 0 10px;">'
            + L(s["time"], f"color:#ffffff;background:{NIGHT};font-weight:900;"
                "padding:4px 14px;border-radius:999px;letter-spacing:.1em;")
            + L("　" + s.get("tag", ""), f"color:{GRAY};font-size:12px;") + "</p>"
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:0 0 10px;">'
            + L(s["heading"]) + "</p>" + paras + "</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border-radius:10px;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="夜空标注：",
                wrapper_style="margin:6px 24px 2px;"))
    # 烟花金句
    if a.get("quote"):
        H.append(
            f'<section style="padding:24px 24px 0;"><section style="background:{NIGHT};'
            f'border-radius:12px;padding:20px 18px;text-align:center;">'
            f'<p style="{SANS}font-size:13px;color:{GOLD};margin:0 0 10px;letter-spacing:.4em;">'
            + L("✦ ✦ ✦") + "</p>"
            f'<p style="{SANS}font-size:18px;line-height:1.7;font-weight:800;color:#ffffff;margin:0;">'
            + L(a["quote"]) + "</p></section></section>")
    # 零点收尾
    H.append(
        f'<section style="padding:22px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{PINK};margin:0 0 12px;letter-spacing:.25em;font-weight:900;">'
        + L("00:00 · 新年快乐") + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
        + rich(a["ending"], bold) + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:#c2185b;margin:0 0 14px;">'
        + L(a["question"]) + "</p>"
        f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
        + L("觉得有用，点个在看，转发给今晚还没图的那个朋友。关注「你的公众号」，明年见。")
        + "</p></section>")
    if a.get("footnote"):
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<p style="{SANS}font-size:12px;line-height:1.8;color:#a79fc0;margin:0;">'
            + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)
