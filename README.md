# OpenClass Plugins

| 插件 | 用途 | 客户端 |
| --- | --- | --- |
| [Agent的自动管理](plugins/openclass-connect/README.md) | 本人登录后选择课程、权限和有效期，委托 Agent 编辑、投稿、审核与合并 | Codex |
| [OpenClass Course](#openclass-course) | 从教材制作本地课程文件和教学问答 | Codex、Claude Code |

## Agent的自动管理 · Remote course collaboration

支持单课节副本、批量后台任务、演示与测验一次保存、PR 审核和合并。可使用 [oc 命令行工具](cli/README.md) 通过本人已授权的 Codex 连接跟踪任务。

```sh
codex plugin marketplace add https://github.com/Qianhao-Li/openclass-course-plugin.git
codex plugin add openclass-connect@openclass-plugins
```

已有这个 Git 插件源时，先运行 `codex plugin marketplace upgrade openclass-plugins`，再执行上面第二行。安装后在 Codex 连接 `openclass-courses`，或由本人运行 `codex mcp login openclass-courses`。请本人在 OpenClass 官网登录、核对范围并确认。可包含、排除或全选现有课程，单独设置以后新增课程的权限。有效期可选 1 小时、7 天、30 天或长期。也可选择「全部自有课程 · 长期全权」，同时授权现有和以后新增的合资格自有课程，随时可撤销。

> 在已授权的四门课中各找一处适合交互演示的内容，说明学生该操作什么、能学到什么。先给方案，暂不保存。

[协作插件安装与使用 / Setup and examples](plugins/openclass-connect/README.md) · [权限说明 / Privacy](plugins/openclass-connect/PRIVACY.md) · [管理授权 / Manage access](https://open-classes.com/auth/agent-access)

In Codex, connect the server and personally sign in to OpenClass. Choose individual rights and a duration of one hour, seven days, thirty days or until revoked. Future courses you own can have their own permissions. You can review text and math, add interactive exercises in private forks and propose multiple lessons in one PR per course. The owner can also delegate PR review and merging separately for each course.

## OpenClass Course

[下载制课插件 / Course ZIP](https://github.com/Qianhao-Li/openclass-course-plugin/releases/download/v1.5.0/openclass-course-plugin.zip) · [OpenClass](https://open-classes.com/) · [使用教程 / Guide](https://open-classes.com/plugin) · [MIT](LICENSE)

用 Codex 或 Claude Code 把你有权使用的教材、讲义和练习做成可编辑的 OpenClass 课程。每课有完整板书、逐段讲解、难点追问和总结。已有课程可查看分支上的教学顺序，也能导出跨 Agent 使用的交换包。

Build editable OpenClass courses from your own teaching materials. The plugin includes a skill for authoring interactive boards, inspecting RIDOC teaching sequences and exporting Agent Packages. Install it from this GitHub repository using your client's plugin commands.

## 1 · 安装制课插件 / Install OpenClass Course 1.5.0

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

已从完整 GitHub 仓库安装过插件源时，可以运行下面的更新命令。仅有管理插件的本地源需要使用包含制课插件的完整插件源。

~~~sh
codex plugin marketplace upgrade openclass-plugins && codex plugin add openclass@openclass-plugins
~~~

~~~sh
claude plugin marketplace update openclass-plugins && claude plugin update openclass@openclass-plugins
~~~

安装后重开客户端或新建会话。Codex 里输入 `$` 搜索 OpenClass，Claude Code 中输入 `/` 搜索 openclass-course。客户端选择器还可能显示插件前缀。可以运行 `codex plugin list` 或 `claude plugin list`，确认能看到 `openclass@openclass-plugins`。已安装同名单独 Skill 的用户可在选择器中选插件提供的版本。

Start a new session, look for OpenClass in the skill picker and attach your files. Check `codex plugin list` or `claude plugin list` for `openclass@openclass-plugins`.

### 从 ZIP 安装 / Install from ZIP

下载上面的发行包并解压到一个可以长期保留的目录。进入解压后的 `openclass-course-plugin` 目录。保留以点开头的文件夹，再按客户端选择一条命令。安装后保留此目录，供本地插件源使用。

Extract the release ZIP to a permanent location. In the extracted directory containing `.agents`, `.claude-plugin` and `plugins`, run one command. Leave that directory in place as your local marketplace.

```sh
codex plugin marketplace add "$PWD" && codex plugin add openclass@openclass-course-local
```

```sh
claude plugin marketplace add "$PWD" && claude plugin install openclass@openclass-course-local
```

ZIP 仅包含制课插件，插件源名为 `openclass-course-local`。若已有仅含课程管理插件的本地源，可用此 ZIP 并存。选择一种方式安装制课插件即可。升级本地 ZIP 时在原目录更新解压内容，再从该本地源更新插件。

The ZIP contains only the course authoring plugin. Its separate local catalog can coexist with a connector-only installation. Choose one installation method for course authoring. For ZIP updates, replace the extracted course files in the original location and update the plugin from that catalog.

## 1.5.0 · 三种起点与逐课标签 / Three ways to plan a course

教材按目录。题库按知识和方法的先修关系编排，先讲基础与例题，再做变式，最后安排综合迁移和独立验收。目标驱动从结课任务和达标标准倒推，按学习者的缺口补齐子能力，可以没有附件。两种新模式都交付课程总包、按模块编号的逐课文件夹和可点击的学习路线。详细流程见[课程设计](plugins/openclass/skills/openclass-course/references/design.md)。

> 用这四年的高考数学题和模拟题做课。逐卷清点小问，分批解题核验，合并真重复，保留变式。按先修关系讲解，最后留新题独立检验。先给课表和题量统计，隐藏学生端出处。

> 我会算平均数，希望能独立判断合并两组数据后的平均数。请用原创算例安排三课，最后用新情境检验我能否说明为什么需要加权。

每节都由制课 Agent 按内容选标签，例如「用切线判断变化趋势 #导数 #切线」。标签同时写入课名和 RIDOC 元数据。多词标签可写成 #[Linear algebra]。发布后在社区点标签，或搜索 #导数。在工作空间选中单节课，使用“编辑课节标签”修改并预览课名。已发布版本保持原样，提交并发布新版本后读者才能看到修改。

With a book, follow its table of contents. With a finite set of problems, inventory and solve them in batches, preserve variants and build a prerequisite sequence from examples to independent assessment. With a goal, work backwards from a measurable final task, then teach the missing skills in order. The last two modes include numbered module folders and an offline learning path. Each lesson carries its own reviewed hashtags in both its title and its RIDOC metadata. [Design guide](plugins/openclass/skills/openclass-course/references/design.md).

[1.4.0 Skill](https://github.com/Qianhao-Li/openclass-course-skill/releases/tag/v1.4.0) · [1.4.0 Plugin](https://github.com/Qianhao-Li/openclass-course-plugin/releases/tag/v1.4.0)

## 1.4.0 · 逐课独立审阅 / Independent lesson review

写课 Agent 先讲解每段板书，再回答针对难点的追问。另一位审阅者先读原件，独立列出题目、小问和预期答案，随后逐段核对讲解、解法、图表和控件。发现缺漏就返修，下一轮复查每条意见。更新课稿、来源或图形后，受影响的课需重新审阅。

正式打包需要宿主安排独立 Agent 或另一位协作者。暂时无法安排时，请保留待审预览和作者工作目录，之后从原目录续审。仅向学生分享成品。脚本检查记录和内容版本，审阅身份由宿主确认。详见[逐课审阅与返修](plugins/openclass/skills/openclass-course/references/review.md)。

An independent reviewer builds an inventory from the original materials before opening the draft. The reviewer checks each explanation, solution and interactive visual. After revisions, the reviewer verifies the fixes against the source. Only approved lesson versions enter the final package. The host assigns a separate agent or collaborator. Without a reviewer, keep the preview and private workspace for later review. [Review workflow](plugins/openclass/skills/openclass-course/references/review.md).

> 把第一节讲义和配套练习做成一节互动课。逐段先讲后问，隐藏所有出处。请独立审阅每个小问和演示，修订后复审，再交付 .ridoc。

## 从零开始制作课程 / Start with your materials

提供资料和一句需求即可，无需 OpenClass 账号或预制目录。Agent 先看教材目录和正文、项目 README 与教学文件，再按实际教学小节列出课表。没有教学目录时，Agent 会根据内容和学习目标组织课程。原件目录和课程计划分开保存，每课可追溯至原页或项目文件。

- **整本制作**　“为初学者讲完这本书，每个最小教学小节一课，附上逐步讲解和难点追问。”
- **分别制作**　“两本书分别做成两套课，保留各自顺序。”
- **合并或主辅**　“融合两本书，重复概念只讲一次，保留不同解法。”也可以说“以第二本为主，第一本只补例题。”
- **讲练配套**　“每讲完一节就接同节训练。答案册只用于核对。”
- **项目学习**　“按这个 GitHub 教学仓库的课程顺序制作全套课。”对软件项目可以指定“沿调用链讲清实现，并用测试验证每一步。”
- **先看规划**　“只给我课表、预计课数和来源位置，先不写课。”

如果只给了两本独立教材并说“帮我制课”，Agent 会先问是分开、融合还是指定主教材。回答后在同一对话继续。已确认编排和出处后即可批量制作。项目地址使用 HTTPS 仓库根链接或本地目录。首次获取链接需要联网，仅读取授权快照中的支持文件，不运行项目代码。扫描件由 Agent 查看原页，受限或缺失的资料会单列说明。

Attach your files or provide a GitHub repository and say what learners should achieve. No prebuilt syllabus or platform upload is required. The agent checks the original hierarchy, asks about consequential ambiguity, then maps the smallest teachable units to lessons. Ask for separate courses, one integrated course, a primary source with supplements or a custom path. For an outline only, say so explicitly.

### 先讲后问 / Teach first, then follow up

新课按板书从上到下逐项讲解。老师先把当前一步讲清，再由预设学生针对误解、推理、边界或应用提出问题，老师随即解答。需要时连续追问，简单项可以直接往下讲，末尾由老师归纳全课。主讲不需要学生先发问。原有课包保持原样。

> 按板书顺序教我这节课。先讲清每一步，遇到容易误解的地方，让学生提出具体疑问，再用例子或反例解答。

The teacher opens each board section. A student may then ask one or more targeted questions about the reasoning, an assumption or a counterexample. Each is answered before the next section. A recap ends the lesson. Existing courses retain their original exchanges.

[讲课顺序与课稿示例 / Teaching guide](plugins/openclass/skills/openclass-course/references/teaching.md)

### 出处由创作者决定 / Choose which sources learners see

制课前，Agent 会确认学生应看到哪些出处。已经说清的选择会直接采用。只说“部分显示”时，Agent 会追问具体内容。题干、答案和解析可以分开处理，也可以限定书名、页码、题号、章节或图表。

- **全部显示**　“各段标明参考资料，题目、答案、解析分别标明对应的书名和页码。”
- **部分显示**　“只给《五三高考》的题干标书名和页码，答案与解析照常讲，不标出处。”
- **不显示**　“学生看到的课里不标任何出处。备课时照常核对原题和答案。”

The agent confirms whether learners should see all, selected or no citations. For a partial choice, specify the content and details to show. For example, cite the book and page for questions only. Answer keys and solution notes remain available for author verification without exposing their locations to learners. Keep the author workspace private.

[出处规则与课稿示例 / Citation examples](plugins/openclass/skills/openclass-course/references/citations.md)

[资料分析与规划示例 / Planning examples](plugins/openclass/skills/openclass-course/references/planning.md)

## 2 · 第一次制课 / First lesson

原生制课需要 Python 3.13+、Node.js 22.19+、npm 和 Git。首次使用时，按客户端提示允许安装固定版本的公开读取器、Studio 依赖与 Chromium。单独读课只需 Git 和 Python 3.11+。插件安装与运行环境准备分开进行。ZIP 可以用作本地插件源，首次准备依赖仍需联网。

Full course authoring requires Python 3.13+, Node.js 22.19+, npm and Git. On first use, let your agent run setup to download the public Studio and reader dependencies and Chromium. Inspection alone needs Git and Python 3.11+. Setup needs internet access even for a ZIP installation.

在 Codex 中选 `$openclass:openclass-course`，或在 Claude Code 中选 `/openclass-course`。附上讲义、练习和答案，写明读者、范围和要求。可以直接这样说。

> 给刚学运动学的高中生讲第一节。先讲概念，再做对应练习。让学生拖动时间轴、改变加速度，解释图像和位移的关系。逐题讲解，独立审阅并修正后，给我本地 RIDOC 课程包。

> Use the first chapter and its matching exercises. Teach the graphs with an interactive slider. Include a worked solution for each question and save a local RIDOC course after independent review.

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
