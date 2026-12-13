# oc · OpenClass 课程协作命令行

需要 Python 3.10+、本机 Codex 和已启用的「Agent的自动管理」1.7。使用者先在插件设置中亲自连接 OpenClass。命令只通过已授权的 Codex MCP 连接工作，不读取密码或令牌，不提供登录和代同意功能。

在发行包中下载 `oc` 后可直接运行 `python3 oc --help`。在 Git 仓库根目录可运行 `./cli/oc --help`。以下命令假定已将可执行文件放入 PATH。结果输出为逐行 JSON，编号与 JSON 文件名请换为实际值。

```sh
oc course list --all-pages
oc course inspect --repository "$REPO" --all-pages
oc lesson --repository "$REPO" --lesson "$LESSON" -i read-original.json
oc fork --repository "$REPO" --lesson "$LESSON" --operation bio-draft-1 -i version.json
oc task wait "$TASK" --timeout 300
oc lesson --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" -i blocks.json
oc preview-component --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation bio-preview-1 -i example.json
oc commit-component --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation bio-save-1 -i checked.json
oc diff --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation bio-diff-1 -i saved-version.json
oc pr create --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation bio-pr-1 -i submission.json
oc pr list --repository "$REPO"
oc task list --batch four-lessons --all-pages
oc task status "$TASK"
oc task pause "$TASK"
oc task resume "$TASK"
oc task cancel "$TASK"
```

每个长操作都返回回执。每步先用 `oc task wait` 核对 state 为 completed 并读取 result，再使用返回的版本、草稿编号、预览编号或比较编号。等待时间达到上限只结束查询，返回码为 2，服务端继续执行。请求时限与等待预算可用 OC_RPC_SECONDS、OC_WAIT_SECONDS 调整。未收到回执时重新发送相同输入与操作编号。needs_check 时先查副本和 PR。

- read-original.json 使用 `{"original":true,"section":"blocks"}`。version.json 和 saved-version.json 各用 `{"revision":"实际版本摘要"}`。blocks.json 使用 `{"section":"blocks"}`。
- example.json 提供 draft 中的 revision、block、anchor、position、component，可选 companions。checked.json 使用完全相同的输入并加入 preview_id 和 label。submission.json 提供当前副本的 revision、comparison_id、title、description。
- 文字或公式用 preview 和 commit。revert 仅生成反向修改预览，需要最新 revision、path 和原改动的 before、after，随后仍需明确提交。branch 与 fork 都创建独立的私有课节副本。
- pr review、approve、reject、merge 和 revise 对应同名 MCP 操作，使用 -i 输入相应参数。审批必须核对最新 PR 版本、全部审核证据和目标版本。合并会修改原课。
- push 是批量提交独立任务的入口。使用 `oc push --batch four-lessons -i tasks.json`，文件为数组，每项包含 tool、operation_id 和 arguments。每项的 arguments 都必须有 repository_id。不同课程独立完成，部分成功时使用相同批次和编号查询或恢复。一次批次内只提交没有前后依赖的步骤，不批量批准或合并。

## 在不同课程中复用交互内容

只把自己创作或有权复用的组件放进本地库。输入 JSON 仅包含 component 和可选 companions。位置、课程、账号和授权参数不属于组件包。

```sh
oc library pin -i model-and-quiz.json
oc library list
oc library show "$VERSION"
oc library diff "$VERSION" "$NEXT_VERSION"
oc preview-component --component-version "$VERSION" --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation example-preview -i location.json
oc commit-component --component-version "$VERSION" --repository "$REPO" --lesson "$LESSON" --draft "$DRAFT" --operation example-save -i checked-location.json
```

每个版本由 SHA-256 标识，默认保存在本机 ~/.local/share/openclass/components。可通过 --library 指定独立目录。更新时再次 pin 得到新版本，再 diff 对照。换课时用相同组件版本和新课自己的位置、授权和预览编号。新版本只在本人选择应用后进入相应的课程副本，库中操作不会修改已发布课程。服务端预览仍须校验组件和读数。