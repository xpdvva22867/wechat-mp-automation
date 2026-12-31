# 骨架脚本共用小工具：span leaf 包裹、**加粗** 解析
import re

def L(t, style=""):
    return f'<span leaf="" style="{style}">{t}</span>'

def rich(text, bold_style):
    """把 **x** 转成加粗落点，其余普通文本，全部 span leaf 包裹。"""
    parts = re.split(r"\*\*(.+?)\*\*", text)
    out = ""
    for i, part in enumerate(parts):
        if not part:
            continue
        out += L(part, bold_style if i % 2 == 1 else "")
    return out

def img(src, style="max-width:100%;height:auto;display:block;margin:0 auto;"):
    return f'<p style="margin:10px 0;text-align:center;"><img src="{src}" style="{style}"/></p>'

def figure(src, caption=None,
           img_style="max-width:100%;height:auto;display:block;margin:0 auto;",
           caption_style="font-size:12px;color:#8a8a8a;text-align:center;",
           caption_prefix="", wrapper_style="margin:14px 0;"):
    """图片组件（硬规则：图上文下）。

    图片与图注包在同一个 section 里不可拆分：图片在上，
    图注小字紧贴图片正下方（margin-top 6px）。
    粘贴进公众号后占位图会消失、只剩图注，补图时必须把
    真图插到图注上方、与图注相邻，绝不能插到图注之后，
    否则图注会跑到图片上方（2026-12-27 纠正）。
    """
    html = (f'<section style="{wrapper_style}">'
            f'<p style="margin:0;text-align:center;"><img src="{src}" style="{img_style}"/></p>')
    if caption:
        html += (f'<p style="{caption_style}margin:6px 0 0;">'
                 + L(caption_prefix + caption) + "</p>")
    return html + "</section>"
