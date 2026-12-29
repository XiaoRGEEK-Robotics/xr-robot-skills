# 小 R 科技 · XiaoRGEEK Robotics

用 AI 修改小鸭子的训练奖励，或在换网后重新找到机器人。按要做的事情选择技能。

| 我想做什么 | 从这里开始 | 需要小鸭子开机吗？ |
| --- | --- | --- |
| 让 AI 帮忙改训练配方，在电脑上试跑 | [RL 快速入门](docs/quickstart.md) · [xiaorgeek-rl](skills/xiaorgeek-rl/SKILL.md) | 不需要，准备好本机仿真资源即可 |
| 配网、重连、确认设备能力和授权 | [xiaorgeek-robot](skills/xiaorgeek-robot/SKILL.md) | 离线练习可关机，连接设备时需开机 |

## 先让 AI 帮你改一次奖励

已有 XiaoRGEEK RL 1.2.4 的 DUCK GEN3 双角款用户，打开「RL 训练台 → 自定义动作 → 鸭嘴开合」。这次把第一阶段张嘴的奖励权重从 2 调到 4，保留原有的角度和时间要求。

- **普通聊天助手**　从编辑页导出配方，交给 AI 修改，回到原编辑页导入、比较并试跑。[复制文件提示词](docs/quickstart.md)
- **本机 AI 客户端**　从本仓库安装完整的 [skills/xiaorgeek-rl](skills/xiaorgeek-rl) 目录，再连接 RL 内置的 MCP 服务。AI 可以把建议送回工作台，由你选择是否应用。[安装、连接与排错](docs/ai-guide.md)

> 请从 https://github.com/XiaoRGEEK-Robotics/xr-robot-skills 安装 skills/xiaorgeek-rl，指导我连接本机的 RL。先解释鸭嘴开合模板的奖励规则，不启动训练或操作设备。

连接配置仅保存在自己的电脑上，不要将令牌或连接文件发给 AI。技能提供操作指引，RL 桌面程序及仿真资源需要另外准备。

## 机器人接入 · 离线练习

将 [技能目录](skills/xiaorgeek-robot) 整体交给支持 [Agent Skills](https://agentskills.io/specification) 的客户端，保留目录内的相对路径。也可以直接打开 [示例数据](skills/xiaorgeek-robot/references/reconnect.json)，对照指南阅读。

> 使用 $xiaorgeek-robot 分析离线样例。小鸭子重新连接后，还能走路、鞠躬、跳舞或播放欢迎语吗？请区分未提供、未授权和暂不可用。不要连接设备。

在这个虚构场景里，旧的鞠躬技能已下架，行走和新舞蹈未获授权。播放已获授权但暂不可用。只有查询设备状态同时满足两个条件。

## 连接自己的机器人

先确认本地客户端支持当前型号。配网时在受信任的本地界面输入 Wi-Fi 密码。连接后，根据设备实际返回的身份、权限与能力选择操作。这个仓库只提供指南和样例，不包含 BLE 驱动、MCP 服务、运动策略或固件。安装指南不会获得设备控制权。

## 给集成开发者

[catalog.json](catalog.json) 列出技能名、说明版本、入口文件与 SHA-256 摘要。选择可信的 Git 提交，在同一提交内读取目录和所有文件，核对摘要后整体更新。摘要用于发现内容不一致，信任来源需要独立核验。设备能力和绑定的权限必须单独刷新。切勿将个人数据、设备凭据或家庭配置提交到仓库。

使用 Python 3 在仓库根目录运行 `python3 tools/catalog.py` 可离线核对目录。维护者更新技能并调整版本后，可以运行 `python3 tools/catalog.py --write` 重新生成目录。
