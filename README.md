# 微信公众号自动化运营 · 代码参考

一套用 AI 智能体运营微信公众号的完整代码：官方草稿 API 中转服务、连接器客户端、写稿/排版技能与版式骨架库。仅供参考学习，不含任何公众号文章内容与运营数据。

这套代码解决的实际问题是：**让一个出口 IP 不固定的 AI 智能体，能稳定调用微信公众号官方 API 建草稿**——包括合并多篇草稿、正文图片嵌入、封面素材上传，全部自动化，不需要人工复制粘贴进公众号编辑器。

## 功能一览

- **API 中转服务**（`relay/`）：单文件 Python、零第三方依赖，部署在自有小服务器上。access_token 服务端缓存与自动刷新，AppSecret 只存服务器本地、永不外发。
- **管理后台**：用户名密码登录的 Web 面板，看运行状态、调用日志、草稿数，轮换共享密钥、更新 AppSecret、改密码。
- **连接器客户端**（`connector/`）：调用方 Python 封装，几行代码完成「传正文图 → 传封面 → 建合并草稿」。
- **运营技能**（`skills/wechat_official_account/`）：选题/写稿/审稿/配图方法论、防看腻的文体/人格/骨架三重轮换、37 个排版骨架实现脚本（报纸、聊天、票据、药品说明书、游戏任务面板……整篇借用一种熟悉载体的逻辑排版）。
- **排版技能**（`skills/gzh_design/`）：Markdown 转公众号 HTML，6 套主题 + 主题生成器 + HTML 校验脚本。

## 为什么需要中转服务

微信公众号 API 有 **IP 白名单**限制：调用 `api.weixin.qq.com` 的来源 IP 必须事先在公众号后台加白。而 AI 智能体、云函数、CI 等运行环境的出口 IP 往往不固定、甚至每次调用都轮换，根本加不进白名单（实测同一环境连续调用，微信看到的出口 IP 每次都不同）。

解法是把 API 调用中转到一台自有小服务器：

```mermaid
flowchart LR
    A["AI 智能体 / 脚本<br/>出口 IP 不固定"] -->|"HTTPS + X-Relay-Key"| B["中转服务 relay.py<br/>自有服务器，IP 固定"]
    B -->|"access_token 服务端缓存"| C["api.weixin.qq.com<br/>IP 白名单只加服务器 IP"]
    B -.->|"AppSecret 只存本地 600 权限"| D[("服务器本地文件")]
    E["管理员浏览器"] -->|"用户名密码登录"| B
```

- 服务器 IP 固定，把它加进微信 API IP 白名单即可，一次设置长期有效。
- AppSecret 只存放在服务器本地文件（权限 600），调用方永远接触不到；调用方只拿一个共享密钥（`X-Relay-Key` 请求头）调中转接口。
- access_token 在中转服务内存里缓存，提前 5 分钟判断过期、自动用 AppSecret 换新；调用瞬间过期时自动强制刷新并重试一次，调用方无感知。token 本身永不返回给调用方。
- 中转服务只监听 `127.0.0.1:8731`，由 nginx 反向代理对外提供 HTTPS。

## 目录结构

```
.
├── relay/                              # API 中转服务（部署到自有服务器）
│   ├── relay.py                        #   服务本体：API 中转 + 管理后台（单文件，零依赖）
│   ├── wx-relay.service                #   systemd 单元（开机自启、崩溃重启）
│   ├── deploy.sh                       #   首次部署：装服务、生成共享密钥、配 nginx
│   ├── deploy-admin.sh                 #   升级部署：启用管理后台（根路径代理到中转）
│   └── deploy-tz.sh                    #   时区与日志时间修正示例
├── connector/
│   └── custom.wechat-mp/               # 调用方连接器
│       ├── bin/relay_client.py         #   中转客户端：status/uploadimg/add_material/draft_add
│       ├── bin/wechat_mp.py            #   直连微信 API 的备选客户端（出口 IP 固定时可用）
│       ├── connector.yaml              #   连接器声明
│       └── CONNECTOR.md                #   连接器说明
└── skills/
    ├── wechat_official_account/        # 公众号运营技能
    │   ├── SKILL.md                    #   方法论速查：选题/标题/写稿配额/硬边界
    │   ├── skeletons.md                #   骨架库规格：每套骨架的隐喻、结构与适用题材
    │   ├── skeletons/                  #   37 个骨架实现脚本 + common.py 通用组件
    │   ├── writing-upgrade.md          #   防看腻升级：文体/人格/骨架三重轮换
    │   ├── framework-study-2026-12-30.md  # 叙事框架学习记录
    │   └── upstream/                   #   上游 aiworkskills 技能套件原件（Apache-2.0）
    └── gzh_design/                     # Markdown 转公众号 HTML 排版技能（AGPL-3.0）
        ├── SKILL.md
        ├── references/                 #   6 套主题规格 + 通用组件 + 格式规范
        └── scripts/                    #   HTML 校验、docx 提取等脚本
```

## 部署中转服务

### 前置条件

- 一个微信公众号（个人未认证订阅号即可用草稿接口，见下方「限制」），已启用 AppSecret。
- 一台有固定公网 IP 的小服务器（1 核 1 GB 足够），装有 Python 3、nginx、systemd，并有一个已解析到该服务器的域名 + HTTPS 证书。

### 步骤

1. **改占位符**：把 `relay/relay.py` 里的 `APPID = "wxYOUR_APPID"` 改成你的公众号 AppID，`EGRESS_IP` 改成服务器出口 IP（仅用于后台展示）。
2. **上传并部署**：把 `relay.py`、`wx-relay.service` 传到服务器 `/root/`，运行 `deploy.sh`。它会：
   - 把服务装到 `/root/wx-relay/`（目录权限 700），systemd 开机自启；
   - 现场生成共享密钥 `shared_key` 和一次性 AppSecret 设置令牌（权限 600）；
   - 给 nginx 加 `/wx-relay/` 反向代理到 `127.0.0.1:8731`（请求体上限 32 MB，容纳 base64 图片）；
   - 自检服务状态并打印共享密钥与设置链接（只在部署终端出现一次，妥善保存）。
3. **加 IP 白名单**：在微信开发者平台把服务器出口 IP 加进 API IP 白名单。
4. **填 AppSecret**：打开部署输出的一次性设置页 `https://your-server.example.com/wx-relay/setup/<token>`，填入 AppSecret。它只保存在服务器本地，保存后链接立即失效。
5. **（可选）启用管理后台**：运行 `deploy-admin.sh` 把域名根路径代理到中转服务，生成一次性管理员设置令牌；打开 `/setup-admin/<token>` 创建管理员用户名密码，之后访问域名根路径即可登录后台。
6. **验证**：用共享密钥调一次 `draft_count`（见下方 API 示例），能返回草稿数即全链路打通。

> 部署脚本按「root + nginx 配置在 `/root/conf/nginx.conf`」的环境写的，路径不同请按你的环境调整脚本中的对应位置；核心逻辑（装服务、生成密钥、加代理、自检）可直接参考。

## 中转 API 参考

所有调用都是 `POST https://your-server.example.com/wx-relay/api`，请求头带 `X-Relay-Key: <共享密钥>`，请求体为 JSON，用 `action` 字段区分操作。响应为微信官方接口的原始 JSON（透传），或中转层自己的错误结构 `{"ok": false, "error": ...}`。

| action | 说明 | 请求字段 | 成功响应要点 |
|---|---|---|---|
| `status` | 中转状态 | — | `configured`（AppSecret 是否已设置）、`token_cached` |
| `get_token` | 确认 token 可用（不返回 token 本身） | — | `expires_in` 剩余秒数、`cached` 是否命中缓存 |
| `uploadimg` | 上传正文图片，返回微信 CDN 地址 | `filename`、`content_base64` | `url`，嵌进正文 HTML 的 `<img src>` |
| `add_material` | 上传永久素材（封面图） | `filename`、`content_base64`、`type`（默认 `image`） | `media_id`，用作草稿的 `thumb_media_id` |
| `draft_add` | 建草稿，支持合并多篇 | `articles` 数组（或 `payload` 原样透传） | `media_id`，草稿组 ID |
| `draft_count` | 查草稿箱数量 | — | `total_count` |
| `draft_list` | 列草稿（防重复核对用） | `offset`、`count`（≤20）、`no_content` | 草稿列表 |
| `draft_delete` | 删除草稿组 | `media_id` | `errcode: 0` |
| `datacube` | 数据统计接口透传 | `api`、`begin_date`、`end_date` | 微信 datacube 原始响应（需企业认证，见「限制」） |
| `stats` | 聚合统计（关注/阅读/分享趋势） | `days`、`force` | 分段拉取后聚合，缓存 10 分钟 |

curl 示例（查草稿数）：

```bash
curl -s -X POST https://your-server.example.com/wx-relay/api \
  -H "X-Relay-Key: <共享密钥>" \
  -H "Content-Type: application/json" \
  -d '{"action": "draft_count"}'
```

错误约定：鉴权失败返回 401；AppSecret 未设置返回 503 `not_configured` 并附中文提示；微信侧错误原样透传（含 `errcode`/`errmsg`），便于按官方错误码排查。

⚠️ **防重复**：微信 `draft/add` 接口不防重。调用超时或连接中断时，草稿可能已经建好——重试前务必先用 `draft_list` 核对草稿箱，确认没建成才重发，否则会出现一模一样的重复草稿组（实测踩过）。

## 客户端用法

`connector/custom.wechat-mp/bin/relay_client.py` 是调用方封装：改掉顶部的 `RELAY_URL` 为你的中转地址，把共享密钥放进 `KEY_FILE` 指向的本地文件（权限 600），即可：

```python
from relay_client import uploadimg, add_material, draft_add, draft_count

# 1. 正文图逐张上传，拿到微信 CDN 地址后嵌进 HTML
img_url = uploadimg("card1.jpg")
content_html = f'<section><img src="{img_url}"/><p>图注紧贴图片下方</p></section>...'

# 2. 封面图上传为永久素材
thumb_id = add_material("cover.jpg")

# 3. 建合并三篇草稿（articles 数组里放几篇就是几篇合并）
media_id = draft_add([
    {"title": "第一篇标题", "author": "作者", "digest": "摘要",
     "content": content_html, "thumb_media_id": thumb_id,
     "need_open_comment": 1},
    {"title": "第二篇标题", "...": "..."},
    {"title": "第三篇标题", "...": "..."},
])
print("草稿组 media_id:", media_id, "当前草稿数:", draft_count())
```

命令行自检：`python3 relay_client.py status` / `python3 relay_client.py draft_count`。

## 管理后台

部署 `deploy-admin.sh` 后，域名根路径即管理后台（用户名密码登录，密码以 PBKDF2 哈希存储，会话 cookie 为 HttpOnly + Secure，连续登录失败 5 次锁定 5 分钟）：

- **运行状态**：AppSecret 是否已配置、access_token 缓存剩余时间、草稿箱数量、服务运行时长、北京时间时钟；
- **最近调用日志**：每次 API 调用的动作与结果（北京时间戳；日志不记录 URL 路径与任何密钥）；
- **密钥管理**：查看/轮换共享密钥（轮换后记得同步更新调用方配置）、更新 AppSecret；
- **账号安全**：修改管理员密码。

## 运营技能与骨架库

`skills/` 下是给 AI 智能体读的方法论文档 + 可执行脚本，智能体写稿时先加载技能再动手：

- **`wechat_official_account/SKILL.md`**：选题公式（具体场景 + 普遍痛点 + 可行动）、标题规则（15–29 字、锚定强实体、信息缺口）、写稿配额（工具类 800–1100 字、开头 150 字定生死、加粗落点每约 100 字一处、金句恰好一处）、图片规则（4–5 张信息图、图上文下、图注紧贴图片下方）。
- **`skeletons.md` + `skeletons/`**：排版骨架库。核心思想是**骨架隐喻**——整篇借用一种读者熟悉的载体（报纸、聊天记录、票据、药品说明书、游戏任务面板、快递面单、时间线……），开头、推进、收尾都按那个载体的逻辑走，而不是同一骨架换颜色。每个骨架有规格文档和对应的 Python 实现脚本，`common.py` 提供图+图注等通用组件。轮换规则：与最近两篇骨架不同。
- **`writing-upgrade.md`**：防看腻三重轮换——文体（故事/清单/对比/测评/教程/观点/复盘）× 人格（深夜老友/行业观察者/锐评记者/幽默讲述者/技术极客）× 骨架/图片媒介，三层都与前两篇不同；标题公式、开头类型、结尾互动形式同样轮换。
- **`gzh_design/`**：Markdown 转公众号 HTML 的排版引擎，6 套主题（摸鱼绿、红白、石墨极简、留白禅意、摸鱼票据、橄榄手记）+ 主题生成器；`scripts/validate_gzh_html.py` 校验公众号 HTML 约束（无 `<style>/<script>/<div>`、样式全内联、文字节点 `<span leaf="">` 包裹等），交付前跑到 0 ERROR / 0 WARNING。

## 一次典型的自动化运营流程

1. 智能体搜热点、按选题限制选定题目，核实事实与官方来源；
2. 按技能方法论写稿（800–1100 字），选一套与前两篇不同的骨架生成 HTML，跑校验脚本；
3. 生成封面（大字标题图）与 4 张正文信息图；
4. 经中转 API 上传正文图与封面，`draft_add` 建合并草稿，图片直接嵌入正文——全程无需人工粘贴；
5. 在公众号后台网页给每篇勾「含 AI 生成内容」、原创声明、赞赏，设定时发表（这几项官方 API 无对应字段，只能后台操作，见「限制」）；
6. 定时发表后文章自动上线；订阅号每天只有 1 次群发通知次数，多组发表时只有一组能开通知，其余静默发表。

## 安全设计

- **密钥不出服务器**：AppSecret 只存服务器本地 600 权限文件；access_token 只在内存缓存、永不返回调用方；共享密钥用常量时间比较（`hmac.compare_digest`）校验。
- **一次性设置页**：AppSecret 与管理员账号都通过一次性令牌链接设置，保存后令牌立即删除；令牌部署时现场生成，不写进任何代码。
- **日志不泄密**：调用日志只记动作与结果码，不记 URL 路径（令牌在路径里）、不记密钥与正文。
- **后台防护**：PBKDF2 密码哈希、登录失败锁定、HttpOnly + Secure 会话 cookie。
- **仓库无个人信息**：本仓库所有 AppID、服务器 IP/域名、账号名均为占位符（见下表），部署时替换为你自己的。

| 占位符 | 替换为 | 出现位置 |
|---|---|---|
| `wxYOUR_APPID` | 你的公众号 AppID | `relay/relay.py`、`connector/.../wechat_mp.py` |
| `YOUR_SERVER_IP` | 中转服务器出口 IP（加白名单的那个） | `relay/relay.py` |
| `your-server.example.com` | 中转服务域名 | `connector/.../relay_client.py`、本文档示例 |
| 「你的公众号」 | 你的账号名 | 骨架模板文案 |

## 限制与已知问题

- **未认证个人订阅号**：官方 `draft/add` 等草稿接口可用（实测），但 API 直接发表/群发、数据统计 datacube 接口需要企业认证——datacube 会返回 `48001 api unauthorized`。本仓库的 `datacube`/`stats` 动作已实现，账号认证后即可用；未认证时阅读数据只能在公众号后台「数据」页看。
- **API 无的字段**：「含 AI 生成内容」标识、原创声明、赞赏开关在 `draft/add` 官方字段表里没有对应参数，必须在公众号后台网页逐篇勾选后再设定时发表。
- **定时发表上限**：后台定时最远只能设约 6 天后；维持 7 天存稿需要滚动补仓（每天补最后一天的量，并给超出窗口的草稿组补设定时）。
- **群发次数**：订阅号每天 1 次群发通知；一天发多组时，其余组只能静默发表（文章照常出现在公众号主页，不推送粉丝）。
- **草稿不防重**：见上方 API 参考的防重复提醒。

## 常见问题

- **调用返回 401 unauthorized**：共享密钥不对。检查调用方 `KEY_FILE` 内容与服务器 `/root/wx-relay/shared_key` 是否一致；后台轮换过密钥后调用方也要同步更新。
- **返回 503 not_configured**：AppSecret 还没填。打开部署时的一次性设置页填入；令牌失效就重新运行部署脚本生成新链接。
- **微信返回 40164（IP 不在白名单）**：服务器出口 IP 没加白，或服务器换了 IP。用 `curl https://api.ipify.org` 在服务器上确认真实出口 IP，再到微信开发者平台加白。
- **微信返回 48001（api unauthorized）**：账号没有该接口权限，常见于未认证账号调 datacube/发表类接口，属平台限制，草稿类接口不受影响。
- **草稿建好了但后台看不到定时**：定时发表的草稿仍留在草稿箱（挂着定时标记），到时间发表后才消失；已设定时的组在后台「定时发表」列表里看，草稿箱只显示未定时的。

## 致谢

本项目站在开源社区的肩膀上，特别感谢以下上游技能的作者们无私开源：

- [aiworkskills/wechat-article-skills](https://github.com/aiworkskills/wechat-article-skills)（Apache-2.0）— 微信公众号 AI 运营全流程 Skill：选题、写稿、审稿、排版、配图、发布。本仓库 `skills/wechat_official_account/upstream/` 为其原件，写稿方法论亦学自于此。
- [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（AGPL-3.0）— 把 Markdown 一键排成可直接粘进公众号编辑器的精致 HTML，6 套精选主题 + 主题生成器 + 双关卡校验。本仓库 `skills/gzh_design/` 为其原件。

没有这些开源工作，这套运营代码无从谈起。欢迎去上游仓库点 Star 支持作者。

## 说明

- 上游技能部分遵循其各自许可证（Apache-2.0 / AGPL-3.0），许可证文件随原件一并保留在仓库内；其余代码供参考学习。
- 本仓库不含任何公众号文章内容、运营数据与密钥；文中流程与数字均为方法论说明。
