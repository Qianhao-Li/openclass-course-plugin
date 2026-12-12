# Agent的自动管理

让 Codex 检查一套 OpenClass 课程、修正板书，向作者发起课程 PR。你在 OpenClass 官网登录，选择一套课程，决定只读或允许在私有副本上修改。原作者在 OpenClass 审阅并决定是否合并。

## 安装与授权

使用支持插件和浏览器 OAuth 回调的 Codex。已在 Codex CLI 0.177.1 的隔离环境验证插件加载和授权协议。需要已注册的 [OpenClass](https://open-classes.com/) 账号。请在你自己的电脑运行以下命令。

```sh
codex plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git
codex plugin add openclass-connect@openclass-plugins
```

已经从 Git 安装过 `openclass-plugins` 的用户，第一行改用 `codex plugin marketplace upgrade openclass-plugins`。下载发行包安装时，解压到长期保留的位置，进入包含 `.agents` 和 `plugins` 的目录，第一行改用 `codex plugin marketplace add "$PWD"`。

1. 在 Codex 的插件或 MCP 设置里连接 `openclass-courses`。如果没有自动出现连接提示，本人可在终端运行 `codex mcp login openclass-courses`。
2. 核对浏览器地址为 `https://open-classes.com`，本人完成登录。仅确认自己刚发起的连接。不要在对话、Issue 或 PR 里发送密码、验证码、回调链接或凭据。
3. 选择自己的课程仓库，或者粘贴其他人公开且允许 Fork 的课程项目地址，点击「核对课程」。
4. 确认作者与课名。默认只读。要修订板书和发起 PR 时，勾选「允许修改私有副本和提交 PR」。完成人机验证并亲自确认。
5. 返回 Codex，开始新对话，选择「Agent的自动管理」。先试用第一条只读指令。

## 试用

**查看授权范围**

> 列出当前授权的课程名称、链接和前十节课，说明我是否允许修改副本。只读，不要发送 PR。

**检查与修改**

> 检查第 8 节，重新推导板书中的公式，核对历史问答。先列出确定的错误、原文和建议，暂不保存。

> 只把我确认的两处错误修到私有副本，给我看修改前后对照。

**提交与跟进**

> 复查这一节的完整差异。如果没有其他改动或冲突，向原作者提交 PR，给我链接。

> 汇总课程的未解决 Issue 和 PR，说明哪些意见已经在当前板书中得到处理。

## 工具与范围

| 工具 | 用途 |
| --- | --- |
| `get_course` | 查看授权范围、目录、版本和修改权限，按标题查课 |
| `read_lesson` | 分页查看板书、历史问答、可替换的文字与公式位置 |
| `list_discussions` | 读取该项目的 Issue、PR 和讨论 |
| `preview_correction` | 按原文、位置和修订号核对修改，不保存 |
| `save_correction` | 在私有 Fork 中保存，首次使用时创建副本 |
| `compare_pr` | 检查整节课的变更、依赖和冲突 |
| `submit_pr` | 发起一份待审 PR，返回 OpenClass 链接 |

每次授权仅覆盖一套课，最长一小时，不自动续期。可在[授权管理](https://open-classes.com/auth/agent-access)撤销，也可退出对应的 OpenClass 网页会话。重新授权时请重新选课，已有私有副本仍可在网站查看。建议在同一次授权里完成预览、保存、核对和提交。

一次可替换同一课节最多 20 处文字或公式。每个 PR 提交该课节在来源分支的全部差异，跨课节请分别提交。当前不改写已有问答、不代发评论、不合并或公开课程。发现版本冲突时，重新读取并让用户核对。提案可能对公众可见。

本仓库提供 Codex 客户端。OpenClass 账号、课程服务与存储由网站运营。参阅[数据与权限说明](PRIVACY.md)、[网站条款](https://open-classes.com/terms)和[许可](LICENSE)。自助排查时可运行 `codex plugin list --marketplace openclass-plugins` 检查安装状态。反馈请使用 [GitHub Issues](https://github.com/Qianhao-Li/openclass-course-plugin/issues)，只提供脱敏的错误信息。

## English

Install the Git marketplace and the `openclass-connect@openclass-plugins` plugin using the commands above. Connect `openclass-courses` from Codex, or run `codex mcp login openclass-courses` yourself. Sign in at OpenClass, choose one of your repositories or a public course that permits forks, review the permissions and approve the connection in your browser. Start a new chat and ask for the authorized course outline.

Read-only access is the default. If you opt in, Codex can preview precise text or math edits, save them to a private fork, compare one lesson at a time and send an OpenClass PR to the author. Only the author can merge. Grants expire after one hour or earlier if you revoke access or sign out of that session.
