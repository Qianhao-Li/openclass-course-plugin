# OpenClass Plugins

| 插件 | 用途 | 客户端 |
| --- | --- | --- |
| [Agent的自动管理](plugins/openclass-connect/README.md) | 本人登录后选择课程、权限和有效期，委托 Agent 编辑、投稿、审核与合并 | Codex |
| [OpenClass Course](#openclass-course) | 从教材制作本地课程文件和教学问答 | Codex、Claude Code |

## Agent的自动管理 · Remote course collaboration

```sh
codex plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git
codex plugin add openclass-connect@openclass-plugins
```

已有这个 Git 插件源时，先运行 `codex plugin marketplace upgrade openclass-plugins`，再执行上面第二行。安装后在 Codex 连接 `openclass-courses`，或由本人运行 `codex mcp login openclass-courses`。请本人在 OpenClass 官网登录、核对范围并确认。可包含、排除或全选现有课程，单独设置以后新增课程的权限。有效期可选 1 小时、7 天、30 天或长期。也可选择「全部自有课程 · 长期全权」，同时授权现有和以后新增的合资格自有课程，随时可撤销。

> 在已授权的四门课中各找一处适合交互演示的内容，说明学生该操作什么、能学到什么。先给方案，暂不保存。

[协作插件安装与使用 / Setup and examples](plugins/openclass-connect/README.md) · [权限说明 / Privacy](plugins/openclass-connect/PRIVACY.md) · [管理授权 / Manage access](https://open-classes.com/auth/agent-access)

In Codex, connect the server and personally sign in to OpenClass. Choose individual rights and a duration of one hour, seven days, thirty days or until revoked. Future courses you own can have their own permissions. You can review text and math, add interactive exercises in private forks and propose multiple lessons in one PR per course. The owner can also delegate PR review and merging separately for each course.

## OpenClass Course

[下载制课插件 / Course ZIP](https://github.com/Qianhao-Li/openclass-course-plugin/releases/latest/download/openclass-course-plugin.zip) · [OpenClass](https://open-classes.com/) · [使用教程 / Guide](https://open-classes.com/plugin) · [MIT](LICENSE)

用 Codex 或 Claude Code 把你有权使用的教材、讲义和练习做成可编辑的 OpenClass 课程。每课有完整板书、逐段讲解、难点追问和总结。已有课程可查看分支上的教学顺序，也能导出跨 Agent 使用的交换包。

Build editable OpenClass courses from your own teaching materials. The plugin includes a skill for authoring interactive boards, inspecting RIDOC teaching sequences and exporting Agent Packages. Install it from this GitHub repository using your client's plugin commands.

## 1 · 安装制课插件 / Install OpenClass Course

先装好 Git 和你要用的客户端，打开终端，只运行对应的一行。支持 macOS、Linux 和 Windows 的 WSL2 环境。插件使用本地命令，需要带有 `plugin` 子命令的客户端。可先用 `codex plugin --help` 或 `claude plugin --help` 检查。

Run one line in a terminal with Git and a recent client installed. Use macOS, Linux or WSL2 on Windows. This adds the OpenClass marketplace and installs the plugin for your user account.

### Codex

```sh
codex plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git && codex plugin add openclass@openclass-plugins
```

### Claude Code

```sh
claude plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git && claude plugin install openclass@openclass-plugins
```

安装后重开客户端或新建会话。Codex 里输入 `$` 搜索 OpenClass，Claude Code 中输入 `/` 搜索 openclass-course。客户端选择器还可能显示插件前缀。可以运行 `codex plugin list` 或 `claude plugin list`，确认能看到 `openclass@openclass-plugins`。已安装同名单独 Skill 的用户可在选择器中选插件提供的版本。

Start a new session, look for OpenClass in the skill picker and attach your files. Check `codex plugin list` or `claude plugin list` for `openclass@openclass-plugins`.

### 从 ZIP 安装 / Install from ZIP

下载上面的发行包并解压到一个可以长期保留的目录。进入解压后的 `openclass-course-plugin` 目录。保留以点开头的文件夹，再按客户端选择一条命令。安装后保留此目录，供本地插件源使用。

Extract the release ZIP to a permanent location. In the extracted directory containing `.agents`, `.claude-plugin` and `plugins`, run one command. Leave that directory in place as your local marketplace.

```sh
codex plugin marketplace add "$PWD" && codex plugin add openclass@openclass-plugins
```

```sh
claude plugin marketplace add "$PWD" && claude plugin install openclass@openclass-plugins
```

## 2 · 第一次制课 / First lesson

原生制课需要 Python 3.13+、Node.js 22.19+、npm 和 Git。首次使用时，按客户端提示允许安装固定版本的公开读取器、Studio 依赖与 Chromium。单独读课只需 Git 和 Python 3.11+。插件安装与运行环境准备分开进行。ZIP 可以用作本地插件源，首次准备依赖仍需联网。

Full course authoring requires Python 3.13+, Node.js 22.19+, npm and Git. On first use, let your agent run setup to download the public Studio and reader dependencies and Chromium. Inspection alone needs Git and Python 3.11+. Setup needs internet access even for a ZIP installation.

在 Codex 中选 `$openclass:openclass-course`，或在 Claude Code 中选 `/openclass-course`。附上讲义、练习和答案，写明读者、范围和要求。可以直接这样说。

> 给刚学运动学的高中生讲第一节。先讲概念，再做对应练习。让学生拖动时间轴、改变加速度，解释图像和位移的关系。逐题讲解，最后给我一份本地 RIDOC 课程包。

> Use the first chapter and its matching exercises. Teach the graphs with an interactive slider. Include a worked solution for each question and save a local RIDOC course.

阅读时可直接说“按学习顺序讲解这份 .ridoc 的第一课”。交换时可说“保留原件，另存为 .agentpkg 并校验转换结果”。

## 3 · 打开课程 / Open your course

在 [OpenClass](https://open-classes.com/) 登录后进入个人主页的「项目」，选择「上传 .ridoc」导入总包。只学某一课时可以导入对应单课，避免重复导入。也可以在 [OpenClass Studio](https://github.com/Qianhao-Li/openclass-studio) 本地打开。网页导入与向公众发布是两个分开的操作。

Sign in to OpenClass and use **Profile → Projects → Upload .ridoc**. Choose the full course or individual lessons. Local Studio can open native courses without a platform account. Keep the native file when exporting an Agent Package for another agent.

## 隐私与反馈 / Privacy and support

插件脚本默认在本机保存，不自动上传教材。宿主和模型可能处理选定的附件和提示。分享前请检查来源、对话、姓名和图片。反馈请用脱敏示例。

Local scripts save outputs on your machine. Your host agent and model may process selected files and prompts. Review the contents before sharing. Use anonymized examples in public reports.

[隐私说明 / Privacy](https://github.com/Qianhao-Li/openclass-course-skill/blob/main/PLUGIN-PRIVACY.md) · [反馈 / Issues](https://github.com/Qianhao-Li/openclass-course-plugin/issues) · [独立 Skill](https://github.com/Qianhao-Li/openclass-course-skill) · [课程事件与格式](https://github.com/Qianhao-Li/agent-package-spec/blob/main/profiles/openclass.lesson/course-scripts.md)

## Development

Run `python3 tests/catalogs.py` to verify both catalogs and the remote plugin package. For the end-to-end test, run `python3 plugins/openclass/skills/openclass-course/scripts/course.py setup`, then `python3 tests/smoke.py`. Tests build a synthetic PDF-based lesson with a slider, reopen it, inspect its teaching steps and verify conversion. No learner files or credentials are included.
