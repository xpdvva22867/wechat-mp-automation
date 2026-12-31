#!/usr/bin/env python3
# 骨架：节点画布（2026-12-28 按主题开发，ComfyUI 篇首用）。
# 整篇是一张节点工作流画布：画布顶栏（刊名+Queue Prompt 按钮）→ 输入节点（痛点）
# → 预览节点（效果速览）→ 节点卡逐节推进（彩色标题栏+端口圆点，节间连线）
# → 保存节点（金句）→ 运行完成互动收尾。配蓝图图纸风图片。
# 输入 article dict：date/title/subtitle/intro/preview[]/sections[{node,color,heading,paras,image,caption}]
#   /quote/ending/question/footnote。图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, BLUE, GRAY = "#1c2b3a", "#1d5fae", "#6b7f93"
BG, CARD, LINE = "#e9f1f9", "#ffffff", "#c3d5e8"
WIRE = "#7fa8cf"

def _wire():
    return (f'<section style="padding:0 24px;"><p style="{SANS}font-size:13px;color:{WIRE};'
            f'margin:0;line-height:1.2;text-align:left;padding-left:26px;">'
            + L("●") + "</p>"
            f'<p style="{SANS}font-size:13px;color:{WIRE};margin:0;line-height:1.15;'
            f'padding-left:26px;">' + L("│") + "</p></section>")

def _node_head(color, label):
    return (f'<p style="{SANS}font-size:12px;color:#ffffff;background:{color};margin:0;'
            f'padding:7px 14px;border-radius:9px 9px 0 0;letter-spacing:.12em;font-weight:900;">'
            + L("●　" + label) + "</p>")

def render(a):
    bold = f"color:{BLUE};font-weight:700;"
    H = [f'<section style="background:{BG};padding:0 0 28px;">']
    # 画布顶栏
    H.append(
        f'<section style="padding:22px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;line-height:1.7;">'
        + L("你的公众号 · 节点画布", f"color:{BLUE};font-weight:800;letter-spacing:.15em;")
        + L("　" + a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.45;font-weight:900;color:{INK};margin:12px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:8px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append(
        f'<p style="{SANS}font-size:12px;margin:14px 0 0;">'
        + L("▶ Queue Prompt　运行", "color:#ffffff;background:#1d5fae;font-weight:800;"
            "padding:5px 14px;border-radius:999px;")
        + L("　workflow.json 已载入", f"color:{GRAY};") + "</p></section>")
    # 输入节点：痛点
    H.append(_wire())
    H.append(
        f'<section style="padding:0 24px;"><section style="background:{CARD};border:1px solid {LINE};'
        f'border-radius:10px;">' + _node_head("#5b4bc4", "输入节点 · 为什么搬回本地") +
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;padding:13px 16px;">'
        + rich(a["intro"], bold) + "</p></section></section>")
    # 预览节点：效果速览
    if a.get("preview"):
        rows = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L("▸ ", f"color:{BLUE};font-weight:900;") + rich(r, bold) + "</p>"
            for r in a["preview"])
        H.append(_wire())
        H.append(
            f'<section style="padding:0 24px;"><section style="background:{CARD};border:1px solid {LINE};'
            f'border-radius:10px;">' + _node_head("#0e7c86", "预览节点 · 效果速览") +
            f'<section style="padding:12px 16px;">{rows}</section></section></section>')
    # 节点卡逐节
    for s in a["sections"]:
        H.append(_wire())
        paras = "".join(
            f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 12px;">'
            + rich(p, bold) + "</p>" for p in s["paras"])
        H.append(
            f'<section style="padding:0 24px;"><section style="background:{CARD};border:1px solid {LINE};'
            f'border-radius:10px;">' + _node_head(s.get("color", BLUE), s["node"]) +
            f'<section style="padding:13px 16px 4px;">'
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:0 0 10px;">'
            + L(s["heading"]) + "</p>" + paras + "</section></section></section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};border-radius:8px;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="图纸标注：",
                wrapper_style="margin:12px 24px 2px;"))
    # 保存节点：金句
    if a.get("quote"):
        H.append(_wire())
        H.append(
            f'<section style="padding:0 24px;"><section style="background:#123a63;border-radius:10px;">'
            + _node_head("#123a63", "保存节点 · Save Image") +
            f'<p style="{SANS}font-size:18px;line-height:1.7;font-weight:800;color:#ffffff;'
            f'margin:0;padding:6px 18px 18px;text-align:center;">'
            + L(a["quote"]) + "</p></section></section>")
    # 运行完成：互动收尾
    H.append(
        f'<section style="padding:22px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{BLUE};margin:0 0 12px;letter-spacing:.2em;font-weight:900;">'
        + L("✓ 运行完成 · 队列已清空") + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
        + rich(a["ending"], bold) + "</p>"
        f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{BLUE};margin:0 0 14px;">'
        + L(a["question"]) + "</p>"
        f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
        + L("觉得有用，点个在看，转发给还在云端排队的朋友。关注「你的公众号」，下一张图纸明天见。")
        + "</p></section>")
    if a.get("footnote"):
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<p style="{SANS}font-size:12px;line-height:1.8;color:#9db2c6;margin:0;">'
            + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)
