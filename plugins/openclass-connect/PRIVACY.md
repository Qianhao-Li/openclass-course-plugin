# 数据与权限说明

## 连接和撤销

只有本人可以在 [OpenClass](https://open-classes.com/) 完成登录、人机验证、选课和授权。请确认你确实从所用客户端发起了这次连接。插件不提供自动注册、自动登录或验证工具。默认只读 1 小时，退出对应网页登录后失效。也可选 7 天、30 天或长期，这三种授权在普通退出后仍有效。访问凭据最长一小时，续期会更换凭据，授权截止时间保持不变。

本人选择当前课程，可为以后新增的自有课程单独选择权限。「全部自有课程 · 长期全权」会填写当前和未来全部合资格自有课的全部权限，可在本人确认前调整。服务端保存经确认的清单、期限、权限、凭据摘要、账号、客户端、授权时间和副本标识，用于校验、撤销和恢复编辑进度。

随时可在[官网管理授权](https://open-classes.com/auth/agent-access)撤销。撤销同时终止访问和续期，更改密码、退出所有设备等账号安全操作也会终止长期授权。已传输内容、保存的副本、投稿和合并不会被撤回。

## 协作任务

任务记录按账号和连接隔离。平台保留操作编号、批次、所选课程、任务参数、结果、当前状态和尝试次数，用于恢复及处理重复请求。默认在 7 天后清理终态任务的详细输入和结果，摘要与去重凭证可继续保留。任务编号和批次名不要含个人信息。网页管理清单仅显示摘要。任务记录不包含登录凭据。取消或撤销无法回退已经写入的内容。

## 课程数据

- 只读授权允许查看所选课程的目录、板书文字、数学公式、组件位置和验证读数、学习历史、Issue 和 PR 讨论。你请求的内容会由 OpenClass 返回给使用中的 AI 客户端。课程可能包含作者或学习者之前的问答，请先确认有权分享。
- 额外授权后，插件可以在用户账号的私有副本中提交新的板书变更，包括文字、公式和交互组件，并向原项目提交或更新 PR。原项目作者可以审阅。公开课程的 PR 可能公开显示，请避免把私人资料写进提案或变更内容。
- 审核和合并仅限本人拥有的课程，分别勾选。审核会将待审变更、现有课节、节点、作者提交的内容和组件参数发送至 AI 客户端。批准和拒绝会记录决定，理由仅作者可见。拒绝会关闭 PR。
- 合并权限允许将已批准的版本写入原课，可能影响公开内容。两项同时授予后，Agent 可以处理自己提交的 PR，执行前无需作者再点击网页确认。撤销授权不会撤回已完成的决定或合并。旧授权需要本人重新选择新增权限。
- OpenClass 服务端为授权管理和限制滥用记录账号、课程、授权状态、操作类型、时间和结果。操作记录按 30 天窗口清理，执行清理的时机为签发新授权。课程副本、历史和 PR 按网站规则保存。
- 这个客户端包不含用户课程、平台密钥或个人凭据。请勿在提示词、GitHub 反馈、截图或日志中提供账户密码、登录验证码、凭据或完整授权回调链接。

更多信息见 [OpenClass 隐私政策](https://open-classes.com/privacy)和所用 AI 客户端的相关条款。插件客户端源码许可与课程内容的使用许可分别适用。

## Data and access

Sign in and approve access in your own OpenClass browser session. A one-hour selection ends with the corresponding web session. Seven-day, thirty-day and ongoing access survive ordinary sign-out. Owners separately opt in to future courses and their permissions. Access tokens last at most one hour. The client renews access with rotating credentials. The service retains credential digests, client and account bindings, timestamps and private fork identifiers. The AI client can receive requested course text, math, interactive component metadata and validation results, learning history and discussions. Editing a private copy and submitting an OpenClass pull request require separate permissions. Owners may separately delegate private diff inspection and PR decisions, and the ability to apply an exact approval. Merging changes the original course. With both permissions, an agent may review and merge the owner’s own submissions. Public proposals may be visible to others. Review changes before sending.

Revoke access on the [OpenClass authorization page](https://open-classes.com/auth/agent-access) at any time. Revocation blocks access and renewal. Password changes and signing out everywhere also invalidate ongoing access. It does not erase prior deliveries, saved forks or submissions. OpenClass keeps authorization and operation records for access management and abuse prevention. Operations older than 30 days are purged when a new grant is issued. See the [platform privacy policy](https://open-classes.com/privacy).
