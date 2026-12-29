# 连接 XiaoRGEEK RL 与 AI 助手

[先体验鸭嘴开合](quickstart.md) · [给 AI 阅读的 Skill](../skills/xiaorgeek-rl/SKILL.md) · [工具清单](../skills/xiaorgeek-rl/references/tools.md)

Skill 教 AI 如何处理配方。MCP 让 AI 在获得授权的电脑上调用正在运行的 RL。只想讨论配方时，可以关闭 MCP，直接[用文件操作](quickstart.md)。

## 安装和更新 Skill

支持从 GitHub 安装技能的客户端，可以直接给它这段话。

> 请从 https://github.com/XiaoRGEEK-Robotics/xr-robot-skills 的 skills/xiaorgeek-rl 目录安装完整技能。保留子目录，核对 catalog.json。已有同名技能时先告诉我版本和来源。完成后告诉我如何启用，暂不连接设备。

手动安装时，从仓库首页选择 **Code → Download ZIP**，解压后把 [xiaorgeek-rl](../skills/xiaorgeek-rl) 整个文件夹导入客户端的技能目录。按客户端要求刷新技能或重新打开会话。检查能否找到 `xiaorgeek-rl`。

更新时从同一可信版本取得整个目录和 [catalog.json](../catalog.json)，核对版本和摘要后替换旧副本。不要保留两份同名技能。GitHub 推送不会自动更新客户端。没有技能安装功能的助手仍可以阅读指南和配方。

## 连接电脑上的 RL

1. 打开 RL，选双角款，点击左下角「CLI／MCP → 启动 MCP」。本机默认地址是 `http://127.0.0.1:8765/mcp`。若端口已占用，改用空闲端口，以 RL 显示为准。
2. 在同一台电脑的可信 AI 客户端添加 **Streamable HTTP** MCP 服务，可取名 `xiaorgeek-rl`。客户端需要支持 Bearer 鉴权和 `2025-11-25` 协议。在 RL 点「MCP 连接配置」旁的「复制」，只粘贴到客户端的**本机服务设置**。有些客户端需要分别配置 URL 和鉴权头。
3. 刷新工具列表，保持 RL 打开。在 AI 中尝试下面的检查。

> 使用 $xiaorgeek-rl 核对当前能用的工具。请读出鸭嘴开合模板的第一阶段和通过条件，用 design_check 检查原始配方。只读，不提交、不试跑、不启动训练、不操作设备。说清楚什么是你实际从 RL 读到的。

成功时，能看到第一阶段「张嘴」的目标、保持时间和校验结果。仅能解释文档不代表已经连通。要回传建议需要 `design_draft` 和 `design_propose`，要本地试跑需要 `design_trial`。缺少其中一项时，改走[文件路线](quickstart.md)。

**连接配置含访问令牌。** 切勿发给聊天窗口、同步到公开仓库或截屏分享。不要开放公网端口。此版本的同一连接还能访问训练与设备任务工具。只读提示无法限制客户端权限，请只连接可信客户端，用完点「停止 MCP」。

### 使用 Codex 的客户端配置示例

若使用支持下列 TOML 配置的本机 Codex，可将这一段并入自己的 MCP 设置，按实际端口调整。`XR_RL_TOKEN` 是示例环境变量名。通过受保护的本机方式为启动客户端的进程提供本次令牌值，不带 `Bearer ` 前缀。不要把真实值写进下面的配置。不要同时添加两个同名服务。

```toml
[mcp_servers.xiaorgeek-rl]
url = "http://127.0.0.1:8765/mcp"
bearer_token_env_var = "XR_RL_TOKEN"
```

如果客户端无法安全配置所需请求头，使用文件路线即可。网页端的 `127.0.0.1` 无法直接指向你的 RL 电脑。

## 出现问题时

| 现象 | 下一步 |
| --- | --- |
| 只有配网和重连的指引 | 检查装的是 `xiaorgeek-rl`。`xiaorgeek-robot` 用于机器人接入。 |
| 无法连接或 401 | 确认 RL 正在运行。重启服务会更换令牌，重新复制配置或更新本机环境变量并重连。 |
| 连接过一段时间后出现 404 | 检查端口和 `/mcp` 路径。会话空闲约 30 分钟会失效，重新连接。 |
| 文件导入失败 | 使用完整的自定义动作配方和 UTF-8 无 BOM 编码。不要导入连接配置、模型包、H03 设置或含 `recipe` 外层的调用参数。 |
| 建议和编辑器不一样 | 只有一个外部建议位置。先导出当前配方，再要求 AI 按此文件修改。不要直接覆盖其他建议。 |
| 试跑没有返回测量值 | 检查本机仿真资源和配方校验结果。先确认上一次调用的状态，避免连续重试。 |

## 开发者附录

安装版使用随附的客户端，命令行和 Python 共用上述 MCP 服务。先在 RL 启动 MCP。以下命令只需提供本机连接文件的**路径**，无需展示文件内容。CLI 每次调用后退出，不要注册成 stdio MCP 服务。

### Mac 安装版

```sh
RL_CONTENTS="$HOME/Applications/XiaoRGEEK RL.app/Contents"
if [ ! -d "$RL_CONTENTS" ]; then RL_CONTENTS="/Applications/XiaoRGEEK RL.app/Contents"; fi
export XR_RL_AUTOMATION_FILE="$HOME/Library/Application Support/XiaoRGEEK RL/automation.json"
xr_rl_local() {
  env ELECTRON_RUN_AS_NODE=1 "$RL_CONTENTS/MacOS/XiaoRGEEK-RL" \
    "$RL_CONTENTS/Resources/app/desktop/automation/cli.cjs" "$@"
}
xr_rl_local tools
xr_rl_local call design_catalog
```

### Windows 安装版 · PowerShell

使用已有的现代 Node.js，实测为 24.17.0。先看 `node --version`。程序目录指包含 RL 可执行文件的那一级。按提示填写路径，不要在输入时额外加引号。

```powershell
node --version
$rlHome = Read-Host 'RL 程序目录'
$env:XR_RL_AUTOMATION_FILE = Read-Host 'RL 中显示的连接文件完整路径'
$rlCli = Join-Path $rlHome 'resources\app\desktop\automation\cli.cjs'
node $rlCli tools
node $rlCli call design_catalog
```

### Python 与参数结构

使用同一安装版内的 `sdk/python/xr_rl.py`。Mac 的模块目录是 `$RL_CONTENTS/Resources/app/sdk/python`，Windows 是程序目录下的 `resources\app\sdk\python`。将该目录加入本次运行的 Python 模块搜索路径，并沿用上面设置的连接文件路径。

```python
from xr_rl import Client

with Client() as rl:
    recipe = rl.call("design_catalog")["templates"]["beak"]
    print(rl.call("design_check", recipe=recipe))
```

CLI 带参数调用时，用 `@check.json` 读取参数文件，例如 Mac 的 `xr_rl_local call design_check "@check.json"`。参数文件须以 `recipe` 字段包裹完整配方，RL 编辑器导入时则直接使用内部配方对象。

## 适用范围

| 环境 | 本次验证 |
| --- | --- |
| Apple 芯片 Mac，RL 1.2.4 安装版 | 界面文件往返、CLI、Python、Codex 客户端工具发现与 MCP 调用、建议回传、短时仿真 |
| Windows x64，RL 1.2.4 标准安装版 | 界面文件往返、Node.js CLI 经 MCP 校验与回传、短时仿真 |
| 其他客户端、Windows 绿色版及其他产品 | 按实际可用接口核对，未逐一实测 |

以上覆盖双角款桌面流程。没有启动正式训练或验证真机动作。新版节点画布、仿真场景编辑和社区技能安装不在本版 MCP 工具范围内。
