# Agent的自动管理

本人登录 OpenClass 后，可以让 Codex 检查课程，在私有副本中修订文字和公式、加入交互板书。每门课可以把多个课节放进一份 PR，原作者既能在网页体验效果、逐节决定，也能按课程委托 Agent 处理审核与合并。

## 安装与授权

使用支持插件和浏览器 OAuth 回调的 Codex。已在 Codex CLI 0.177.1 的隔离环境验证插件加载和授权协议。需要已注册的 [OpenClass](https://open-classes.com/) 账号。请在你自己的电脑运行以下命令。

```sh
codex plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git
codex plugin add openclass-connect@openclass-plugins
```

已经从 Git 安装过 `openclass-plugins` 的用户，第一行改用 `codex plugin marketplace upgrade openclass-plugins`。下载发行包安装时，解压到长期保留的位置，进入包含 `.agents` 和 `plugins` 的目录，第一行改用 `codex plugin marketplace add "$PWD"`。

1. 在 Codex 的插件或 MCP 设置里连接 `openclass-courses`。如果没有自动出现连接提示，本人可在终端运行 `codex mcp login openclass-courses`。
2. 核对浏览器地址为 `https://open-classes.com`，本人完成登录。仅确认自己刚发起的连接。不要在对话、Issue 或 PR 里发送密码、验证码、回调链接或凭据。
3. 选择「仅包含这些课程」或「排除这些课程」。可以全选，课程数量不限。搜索后全选会覆盖所有匹配结果，包括其他页。其他作者允许 Fork 的公开课可以通过链接单独添加。
4. 检查最终授权清单。全选课程默认只读。勾选提案、审核或合并的表头可以为全部适用课程批量授权，也可逐门调整。只有本人拥有的课程可以委托审核与合并。完成人机验证并亲自确认。
5. 返回 Codex，开始新对话，选择「Agent的自动管理」。先试用第一条只读指令。

## 选择范围

- 只想改四科时，选择「仅包含这些课程」，勾选数学、物理、化学和生物，在授权清单勾选「提案」。
- 想授权整个仓库中可用的课程时，在搜索框为空时勾选「全选」。以后新增的课程不会自动加入。
- 想保留少数课程不授权时，选择「排除这些课程」，勾选要保留的课程。切换模式会保留勾选标记并重新计算范围。重新加入的课程恢复只读。
- 之前授予的权限仍沿用原清单。需要修改时请本人重新连接。每次授权最长一小时，账号的请求频率限制保持不变。

## 试用

**查看授权范围**

> 列出当前授权的课程名称、链接和前十节课，说明我是否允许修改副本。只读，不要发送 PR。

**检查与修改**

> 检查第 8 节，重新推导板书中的公式，核对历史问答。先列出确定的错误、原文和建议，暂不保存。

> 只把我确认的两处错误修到私有副本，给我看修改前后对照。

**试做交互效果**

> 先在数学、物理、化学、生物各选一节适合交互演示的课，给出现在的内容、准备改变的变量和预期结果。只预览，暂不保存。

> 确认这四处修改。在对应私有副本中加入动点、位移滑块、滴定曲线和种群变化图。使用课内给出的条件，标明模拟数据，核对读数后按课程分别发 PR，给我链接。

> 把同一门课的第 3 节和第 5 节放进同一个 PR。核对全部差异，遇到预期外的改动先停下。

**作者审核**

在 OpenClass 打开 PR。多课节 PR 可以逐节比较原课和提案，拖动控件或尝试答题。选择接受或拒绝每节改动，核对清单后亲自确认。接受的课节会合成一个课程版本。全部拒绝只关闭 PR。单节 PR 仍在 Studio 里审核合并。未委托时仍由作者本人操作。

**委托 Agent 审核和合并**

1. 从旧版升级后，请本人重新连接并勾选需要的新权限。原有的只读和提案授权不会自动扩大。
2. 每门课分别选择权限。审核允许读取私有对比、批准或拒绝。批准保留 PR 和指定课节，拒绝关闭整份 PR。合并权限允许将有效批准的课节写回原课，单独授予时不能作出批准。
3. 两项一起勾选时，Agent 可按你的指令审核并合并同一 PR，无需再点网页确认，包括你本人提交的 PR。合并会更新原课，对公开课程可能立即可见。只有你拥有的课才能这样授权。

> 审核我的数学课里待处理的 PR，检查每节的推导、单位、答案和交互参数。符合要求的批准并合并，整份都错误的拒绝，证据不足的保留待审。列出每份的理由和结果。

> 仅审核物理课。批准符合条件的课节，保留待合并状态，不合并。

每次合并仅应用批准时的课节和版本。投稿更新、原课变更、关闭重开或出现冲突时，旧批准不能直接使用。正在 Studio 审核的稿件由作者继续处理。

**提交与跟进**

> 复查这一节的完整差异。如果没有其他改动或冲突，向原作者提交 PR，给我链接。

> 汇总课程的未解决 Issue 和 PR，说明哪些意见已经在当前板书中得到处理。

## 工具与范围

| 工具 | 用途 |
| --- | --- |
| `list_courses` | 分页列出本人选定的全部课程及权限，按 next_offset 取下一页 |
| `get_course` | 查看授权范围、目录、版本和修改权限，按标题查课 |
| `read_lesson` | 分页查看板书、历史问答、文字与公式位置、交互组件和插入位置 |
| `list_discussions` | 读取该项目的 Issue、PR 和讨论 |
| `preview_correction` | 按原文、位置和修订号核对修改，不保存 |
| `save_correction` | 在私有 Fork 中保存，首次使用时创建副本 |
| `preview_component` | 校验动点、函数图、滑块、曲线或测验并返回预览检查结果 |
| `save_component` | 在副本中添加组件或替换未绑定表格的组件 |
| `compare_pr` | 按所选课节检查所有改动、依赖和冲突 |
| `submit_pr` | 发起一份待审 PR，返回 OpenClass 链接 |
| `revise_pr` | 更新同一副本、同一组课节的现有 PR，保留讨论 |
| `review_pr` | 分页检查提交内容、课节、组件参数和合并冲突 |
| `approve_pr` | 批准指定课节，其余排除，原课保持不变 |
| `reject_pr` | 拒绝并关闭整份 PR，原课保持不变 |
| `merge_pr` | 仅合并已批准的版本和课节，返回新版本标识 |

每次授权最长一小时，不自动续期。可在[授权管理](https://open-classes.com/auth/agent-access)撤销，也可退出对应的 OpenClass 网页会话。重新授权时请重新选课，已有私有副本仍可在网站查看。建议在同一次授权里完成预览、保存、核对和提交。

一次可替换同一课节最多 20 处文字或公式。每份 PR 包含所选课节在来源分支的全部差异。批量 PR 支持同一门课、原语言、直接 Fork、main 分支下 2 至 50 节有修改的课。不同课程分开发送。原有问答保持不变。插件没有代发评论或独立发布课程的权限。发现版本冲突时，重新读取并让用户核对。提案可能对公众可见。

本仓库提供 Codex 客户端。OpenClass 账号、课程服务与存储由网站运营。参阅[数据与权限说明](PRIVACY.md)、[网站条款](https://open-classes.com/terms)和[许可](LICENSE)。自助排查时可运行 `codex plugin list --marketplace openclass-plugins` 检查安装状态。反馈请使用 [GitHub Issues](https://github.com/Qianhao-Li/openclass-course-plugin/issues)，只提供脱敏的错误信息。

## English

Install the Git marketplace and the `openclass-connect@openclass-plugins` plugin with the commands above. Connect `openclass-courses` in Codex, or run `codex mcp login openclass-courses` yourself. Sign in at OpenClass, include or exclude individual courses, or select all current eligible courses. There is no course count limit. Only courses in the confirmed selection are included. Additional permissions can be set in bulk or individually. The default is read-only. Permission expires within one hour.

Preview corrections, sliders, moving points, graphs, zoomable curves or quizzes. Save requested edits to a private fork. Compare all changes before sending one proposal per course. A batch covers 2 to 50 changed lessons in the main branch of a direct original-language fork. Reviewers can interact with the proposal. Owners can delegate review and merge separately. Review allows approving selected lessons or rejecting and closing the entire PR. Merge applies only an exact approval. With both permissions the agent can handle the full workflow, including the owner’s submissions. Reconnect personally to select new permissions. [Data and access](PRIVACY.md)
