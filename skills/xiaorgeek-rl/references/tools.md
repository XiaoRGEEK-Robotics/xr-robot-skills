# 工具范围 · RL 1.2.4

此表便于辨认工具，实时可用性以本次连接为准。调用前查看返回的 `inputSchema`，按用户意图选择最小操作。列出某个工具不代表用户授权使用。

| 场景 | 查询、校验与预检 | 另有副作用或消耗计算资源 |
| --- | --- | --- |
| 自定义动作 | `design_catalog`、`design_check`、`design_draft`、`design_history` | `design_propose`、`design_trial`、`design_start`、`design_control` |
| 训练作业 | `learning_check`、`learning_list`、`learning_get` | `learning_start`、`learning_stop`、`learning_publish` |
| 独立动作与融合 | `atomic_list`、`atomic_get` | `atomic_train`、`atomic_save_plan`、`atomic_fuse`、`atomic_cancel`、`official_horns_fusion_plan` |
| 实验 | `experiment_list`、`experiment_get`、`experiment_copy_recipe` | `experiment_cancel` |
| 设备与动作序列 | `devices_list`、`task_plans`、`task_preflight`、`task_list`、`task_get` | `task_save`、`task_start`、`task_cancel` |

- 用户只想看实验时，从列表选定记录，按返回的来源和编号查详情。区分初始策略、已训练模型、实验记录和本地保存的动作。不同权重下的得分不能直接比较策略优劣。
- `design_trial` 是一次本机仿真。`design_start` 会启动或续接训练。`learning_publish` 保存到本机「我的动作」，不能据此报告已上传社区。
- `devices_list` 可能包含已保存的离线设备。`task_plans` 是既有动作序列（`schemaVersion: 1` 和 `steps`）。本版未提供新版节点画布编辑、仿真场景编辑、社区资源安装或直接 BLE 配网接口。
- 判断配方和试跑结果不需要设备权限。不要将模拟请求转换成任务启动。真机任务涉及现场授权、设备身份与预检，超出本技能的配方演示范围。
