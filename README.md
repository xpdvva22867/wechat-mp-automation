# 微信公众号自动化运营 · 代码参考

一套用 AI 运营微信公众号的代码：官方草稿 API 中转服务、连接器客户端、写稿/排版技能与版式骨架库。仅供参考学习，不含任何公众号文章内容与运营数据。

## 为什么需要中转服务

微信公众号 API 有 IP 白名单限制，而 AI 助手（或云端运行环境）的出口 IP 往往不固定、加不进白名单。解法是把 API 调用中转到一台自有小服务器：服务器 IP 固定，加进白名单即可；AppSecret 只存放在服务器本地，调用方只拿共享密钥调中转接口，access_token 在服务端缓存、永不外发。

## 目录

- `relay/` — 中转服务（单文件 Python，零第三方依赖）：access_token 服务端缓存与自动刷新、上传正文图/永久素材、建草稿（支持合并多篇）、查草稿数、删除草稿、数据统计接口透传；附用户名密码登录的管理后台（状态、日志、密钥轮换、AppSecret 更新）。含部署脚本与 systemd 单元。
- `connector/custom.wechat-mp/` — 调用方客户端：通过中转服务调微信草稿 API 的 Python 封装与连接器说明。
- `skills/wechat_official_account/` — 运营技能：选题/写稿/审稿/配图方法论、47 套排版骨架的规格与实现脚本（`skeletons/`）、防看腻的文体/人格/骨架轮换方法。含上游 aiworkskills/wechat-article-skills 原件（Apache-2.0，许可证见 `upstream/`）。
- `skills/gzh_design/` — Markdown 转公众号 HTML 排版技能：多套主题与校验脚本（上游 isjiamu/gzh-design-skill，AGPL-3.0，许可证见目录内 `LICENSE`）。

## 使用前要改的占位符

代码里的个人信息已全部换成占位符，部署时替换为你自己的：

- `wxYOUR_APPID` — 你的公众号 AppID（`relay/relay.py`、`connector/.../wechat_mp.py`）
- `YOUR_SERVER_IP` — 中转服务器的出口 IP（加进微信 API IP 白名单的那个）
- `your-server.example.com` — 中转服务的域名
- 「你的公众号」— 骨架模板里的账号名占位

AppSecret、共享密钥、管理员密码都不在仓库里：AppSecret 通过中转服务的一次性设置页填入、只存服务器本地（权限 600）；共享密钥部署时在服务器上生成。

## 说明

- 未认证的个人订阅号可用官方 `draft/add` 建草稿，但 API 直接发表/群发与数据统计（datacube）接口需要企业认证；定时发表走公众号后台网页操作。
- 上游技能部分遵循其各自许可证（Apache-2.0 / AGPL-3.0）；其余代码供参考学习。

## 致谢

本项目站在开源社区的肩膀上，特别感谢以下上游技能的作者们无私开源：

- [aiworkskills/wechat-article-skills](https://github.com/aiworkskills/wechat-article-skills)（Apache-2.0）— 微信公众号 AI 运营全流程 Skill：选题、写稿、审稿、排版、配图、发布。本仓库 `skills/wechat_official_account/upstream/` 为其原件，写稿方法论亦学自于此。
- [isjiamu/gzh-design-skill](https://github.com/isjiamu/gzh-design-skill)（AGPL-3.0）— 把 Markdown 一键排成可直接粘进公众号编辑器的精致 HTML，6 套精选主题 + 主题生成器 + 双关卡校验。本仓库 `skills/gzh_design/` 为其原件。

没有这些开源工作，这套运营代码无从谈起。欢迎去上游仓库点 Star 支持作者。
