#!/usr/bin/env python3
# 骨架：游戏任务面板（2026-12-28 新增创意骨架，浅色羊皮纸版，与深色终端区分）。
# 角色状态栏→主线任务卡（奖励预览=效果速览）→支线任务逐节（难度星级+完成条件）
# →BOSS战（最难一步/常见坑，血条式进度）→任务完成结算屏（金句+奖励清单）→下一章预告互动。
# 输入 article dict：date/title/subtitle/intro/quest{goal,rewards[]}/sections[{kind,stars,heading,paras,image,caption,boss?}]
#   /quote/ending/question/footnote。奖励/经验数字不得编造成功率；图片图上文下（common.figure）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import L, rich, figure

SANS = "font-family:-apple-system,'PingFang SC','Microsoft YaHei',sans-serif;"
INK, GOLD, GREEN, RED, GRAY = "#2b2118", "#d97706", "#15803d", "#b91c1c", "#8a7a63"
PAPER, CARD, LINE = "#f7efdd", "#fffaf0", "#e3d3ae"

def render(a):
    bold = f"color:{GOLD};font-weight:700;"
    H = [f'<section style="background:{PAPER};padding:0 0 28px;">']
    # 角色状态栏：等级 + 经验条式刊头
    H.append(
        f'<section style="padding:24px 24px 0;">'
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:0;line-height:1.7;">'
        + L("你的公众号 · 任务日志", f"color:{GOLD};font-weight:800;letter-spacing:.15em;")
        + L("　" + a.get("date", "")) + "</p>"
        f'<p style="{SANS}font-size:12px;color:{GRAY};margin:10px 0 0;">'
        + L("LV.2026　经验 ", "font-weight:800;")
        + L("████████░░", f"color:{GOLD};letter-spacing:.1em;")
        + L("　限时任务进行中", f"color:{RED};font-weight:800;") + "</p>"
        f'<p style="{SANS}font-size:22px;line-height:1.45;font-weight:900;color:{INK};margin:14px 0 0;">'
        + L(a["title"]) + "</p>")
    if a.get("subtitle"):
        H.append(f'<p style="{SANS}font-size:13px;line-height:1.8;color:{GRAY};margin:8px 0 0;">'
                 + rich(a["subtitle"], bold) + "</p>")
    H.append("</section>")
    # 开场：痛点
    H.append(f'<section style="padding:18px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0;">'
             + rich(a["intro"], bold) + "</p></section>")
    # 主线任务卡：目标 + 奖励预览（效果速览）
    q = a.get("quest", {})
    if q:
        rewards = "".join(
            f'<p style="{SANS}font-size:14px;line-height:1.9;color:{INK};margin:0;">'
            + L("🎁 ", "") + rich(r, bold) + "</p>" for r in q.get("rewards", []))
        H.append(
            f'<section style="padding:20px 24px 0;">'
            f'<section style="border:2px solid {GOLD};border-radius:10px;padding:14px 16px;background:{CARD};">'
            f'<p style="{SANS}font-size:12px;color:{GOLD};margin:0;letter-spacing:.25em;font-weight:900;">'
            + L("主线任务 · 奖励预览") + "</p>"
            f'<p style="{SANS}font-size:15px;line-height:1.8;font-weight:800;color:{INK};margin:6px 0;">'
            + rich(q.get("goal", ""), bold) + "</p>" + rewards + "</section></section>")
    # 支线任务逐节推进；boss 节带血条
    for s in a["sections"]:
        boss = s.get("boss")
        accent = RED if boss else GOLD
        H.append(f'<section style="padding:8px 24px 0;">')
        H.append(
            f'<p style="{SANS}font-size:12px;color:{accent};margin:28px 0 0;letter-spacing:.2em;font-weight:900;">'
            + L(s.get("kind", "支线任务") + "　" + s.get("stars", "★☆☆")) + "</p>"
            f'<p style="{SANS}font-size:17px;line-height:1.6;font-weight:800;color:{INK};margin:4px 0 12px;">'
            + L(s["heading"]) + "</p>")
        if boss:
            H.append(
                f'<p style="{SANS}font-size:12px;color:{RED};margin:0 0 12px;">'
                + L("BOSS 血量 ", "font-weight:800;")
                + L("██████████", "letter-spacing:.05em;")
                + L("　看清规则再动手") + "</p>")
        for para in s["paras"]:
            H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
                     + rich(para, bold) + "</p>")
        H.append("</section>")
        if s.get("image"):
            H.append(figure(
                s["image"], s.get("caption"),
                img_style=f"max-width:100%;height:auto;display:block;margin:0 auto;border:1px solid {LINE};border-radius:8px;",
                caption_style=f"{SANS}font-size:12px;color:{GRAY};text-align:center;",
                caption_prefix="任务地点：",
                wrapper_style="margin:10px 24px 4px;"))
    # 任务完成结算屏：金句
    if a.get("quote"):
        H.append(
            f'<section style="padding:30px 24px 0;">'
            f'<section style="border:2px solid {GREEN};border-radius:10px;padding:16px;background:#f0f7ea;text-align:center;">'
            f'<p style="{SANS}font-size:12px;color:{GREEN};margin:0;letter-spacing:.3em;font-weight:900;">'
            + L("☑ 任务完成 · 结算") + "</p>"
            f'<p style="{SANS}font-size:18px;line-height:1.7;font-weight:800;color:{INK};margin:10px 0 0;">'
            + L(a["quote"]) + "</p></section></section>")
    # 下一章预告式互动收尾
    H.append(f'<section style="padding:22px 24px 0;">'
             f'<p style="{SANS}font-size:15px;line-height:1.85;color:{INK};margin:0 0 14px;">'
             + rich(a.get("ending", ""), bold) + "</p>")
    if a.get("question"):
        H.append(f'<p style="{SANS}font-size:15px;line-height:1.85;font-weight:700;color:{GOLD};margin:0 0 14px;">'
                 + rich(a["question"], bold) + "</p>")
    H.append(f'<p style="{SANS}font-size:13px;line-height:1.9;color:{GRAY};margin:0;">'
             + L("觉得有用，点个在看，转发给还在收藏夹里吃灰的朋友。关注「你的公众号」，下一章任务明天见。")
             + "</p></section>")
    if a.get("footnote"):
        H.append(f'<section style="padding:22px 24px 0;">'
                 f'<p style="{SANS}font-size:12px;line-height:1.8;color:#b3a284;margin:0;">'
                 + L(a["footnote"]) + "</p></section>")
    H.append("</section>")
    return "".join(H)

if __name__ == "__main__":
    from sample_article import ARTICLE
    a = dict(ARTICLE)
    a["quest"] = {"goal": "在旧笔记本上跑起本地大模型",
                  "rewards": a.get("highlights", [])}
    for s, st in zip(a["sections"], ["★☆☆", "★★☆", "★★☆", "★★★"]):
        s["kind"] = "支线任务"; s["stars"] = st
    if a["sections"]:
        a["sections"][-1]["boss"] = True
        a["sections"][-1]["kind"] = "BOSS 战"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "sample_gamequest.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(render(a))
    print(out)
