# 数据与权限说明

## 连接和撤销

只有本人可以在 [OpenClass](https://open-classes.com/) 完成登录、人机验证、选课和授权。请确认你确实从所用客户端发起了这次连接。插件不提供自动注册、自动登录或验证工具。授权返回客户端后，课程访问依赖一份绑定到当前网页登录会话、客户端和本人确认清单的短期授权。课程数量不限，选课支持仅包含、排除和全选。未来新增的课程不自动加入。可以按权限批量设置，也可以逐门调整。

用户可以随时在[官网管理授权](https://open-classes.com/auth/agent-access)。授权最长一小时，不自动刷新。退出对应会话或撤销授权后，后续访问会被拒绝。已传输的内容和已保存的副本、PR 不会因撤销而自动删除。

## 课程数据

- 只读授权允许查看所选课程的目录、板书文字、数学公式、组件位置和验证读数、学习历史、Issue 和 PR 讨论。你请求的内容会由 OpenClass 返回给使用中的 AI 客户端。课程可能包含作者或学习者之前的问答，请先确认有权分享。
- 额外授权后，插件可以在用户账号的私有副本中提交新的板书变更，包括文字、公式和交互组件，并向原项目提交或更新 PR。原项目作者可以审阅。公开课程的 PR 可能公开显示，请避免把私人资料写进提案或变更内容。
- 审核和合并仅限本人拥有的课程，分别勾选。审核会将待审变更、现有课节、节点、作者提交的内容和组件参数发送至 AI 客户端。批准和拒绝会记录决定，理由仅作者可见。拒绝会关闭 PR。
- 合并权限允许将已批准的版本写入原课，可能影响公开内容。两项同时授予后，Agent 可以处理自己提交的 PR，执行前无需作者再点击网页确认。撤销授权不会撤回已完成的决定或合并。旧授权需要本人重新选择新增权限。
- OpenClass 服务端为授权管理和限制滥用记录账号、课程、授权状态、操作类型、时间和结果。操作记录按 30 天窗口清理，执行清理的时机为签发新授权。课程副本、历史和 PR 按网站规则保存。
- 这个客户端包不含用户课程、平台密钥或个人凭据。请勿在提示词、GitHub 反馈、截图或日志中提供账户密码、登录验证码、凭据或完整授权回调链接。

更多信息见 [OpenClass 隐私政策](https://open-classes.com/privacy)和所用 AI 客户端的相关条款。插件客户端源码许可与课程内容的使用许可分别适用。

## Data and access

Sign in and approve access in your own OpenClass browser session. Each grant covers the confirmed list of eligible courses without a course count limit. It lasts at most one hour and cannot renew itself. Courses added later are not included automatically. The AI client can receive requested course text, math, interactive component metadata and validation results, learning history and discussions. Per-course proposal permission allows edits on a private fork and an OpenClass pull request. Owners may separately delegate private diff inspection and PR decisions, and the ability to apply an exact approval. Merging changes the original course. With both permissions, an agent may review and merge the owner’s own submissions. Public proposals may be visible to others. Review changes before sending.

Revoke access on the [OpenClass authorization page](https://open-classes.com/auth/agent-access) or sign out of the corresponding session. Revocation stops further access. It does not erase prior deliveries, saved forks or submissions. OpenClass keeps authorization and operation records for access management and abuse prevention. Operations older than 30 days are purged when a new grant is issued. See the [platform privacy policy](https://open-classes.com/privacy).
