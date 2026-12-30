# Quark Media Toolkit（QMT）· 夸克影视工具箱 · 云电脑 AI 安装流程

适用于全新 Linux AMD64 或 ARM64 单用户持久环境。先核对同一 HOME、后台进程、凭据安全注入和平台能力。已有安装或维护任务需先核对归属，不覆盖、不重复创建。不要导入他人配置。仅访问授权数据，不清场、不真实转存。

安装前请阅读[个人非商业使用许可证](LICENSE)。未经 EricLee2077 事先书面授权，禁止商业使用和二次分发。保留解压目录中的 LICENSE。

## 1. 安装前

确认是用户专用的持久 Linux 环境，支持 AMD64 和 ARM64。先核实防火墙隔离了外部入站连接，包括随机端口，并关闭自动端口转发。PanSou 可能通配监听且未启用认证。无法确认时停止，不能代用户假设已隔离。安装器不会修改防火墙。

使用同一用户和 HOME。先检查 Bash、curl、Python 3.9+、flock、diff、cmp 和 sha256sum。仅在已获系统安装权限时补齐缺项。已有正式部署先核对归属，禁止覆盖、清场或重复创建任务。

## 2. 一次调用

将整段交给一个终端执行。入口与安装包均固定在同一发布标签，校验失败即停止。

~~~bash
set -eu
entry=$(mktemp)
trap 'rm -f "$entry"' EXIT
curl -qfsSL --proto '=https' --connect-timeout 10 --max-time 60 https://raw.githubusercontent.com/EricLee2077/qmt-install/install-2.7.19-r7/bootstrap.sh -o "$entry"
echo "a4b3f88bcfd8d2b612b0aad70117eb6155b6c5a84edafb85a1d371bdafe2de9a  $entry" | sha256sum -c -
bash "$entry" --private-network
~~~

脚本按需补齐 Node.js、ps、bsdtar 和 venv，使用系统 apt 时需要非交互安装权限。其他系统请预装缺项。完整测试通过后并行准备夸克官方 CLI 和 QMT、[PanSou](https://github.com/fish2018/pansou)（Copyright © 2025 fish2018，保留 [MIT 许可](PanSou-LICENSE.txt)）。网络中断后重跑同一段，复用已校验的组件。文件冲突、校验异常或主动停机应先核实，禁止强制覆盖。安装完成仅表示本机检查通过。

## 3. 进入安装环境

后续每个终端和定时任务沿用同一用户、虚拟环境与安全变量。授权前执行以下命令。

~~~sh
. "$HOME/.venvs/qmt/bin/activate"
cd "$HOME/.local/share/qmt-install-2.7.19-r7/QMT-2.7.19"
~~~

## 4. 本人授权

1. 读取 ~/.agents/skills/quarkclouddrive 下的 SKILL.md 和 references/auth.md，按官方要求核对平台、登录状态及权益说明。使用 node 调用该目录 scripts/quark-drive.cjs，按官方 login 引导本人扫码，仅向本人展示一次性授权入口。确认 browse --parent-fid 0 业务成功，不输出文件清单。遇到 -104 停止并说明该平台未被官方识别，禁止伪装环境或索取 Cookie。
2. 优先复用本人已有 TMDB_API_KEY 或 TMDB_READ_ACCESS_TOKEN。缺失时引导[注册](https://www.themoviedb.org/signup)并从[API 设置](https://www.themoviedb.org/settings/api)按实际用途申请，使用平台密钥库注入。只读验证 TMDB 电影 597 的 ID，禁止记录含密钥的 URL。可选字幕密钥为 `SUBDL_API_KEY` 和 `OPENSUBTITLES_API_KEY`，未提供时跳过。不要在聊天、仓库、日志或定时任务正文写入凭据。
3. 仅当官方登录实际生成 codex、cursor、deepseek 或 antigravity 子目录内 config.json 时，在解压根目录执行 python3 -B deploy/quark_cli.py --activate "$auth"，auth 取真实子目录名。成功后将 QMT_QUARK_CLI 持久指向 $HOME/qmt-runtime/quark/current/scripts/quark-drive.cjs 的展开路径。失败保留已验证原 CLI，明确提示 CLI 自动维护未启用。禁止强制升级未知版本。

## 5. 检查与维护

将解压目录 deploy/AI.md 与 deploy/schedule.md 作为本平台 QMT 专用执行说明持久引用，核实下一会话可用。

~~~sh
cd "$HOME/qmt"
python3 -B -m qmt --version
python3 -B -m qmt ops doctor --quick
python3 -B maintenance/auto.py --preview
~~~

检查版本、服务和 CLI。核实后台任务也能访问相同环境。未通过不得报告就绪。

按平台原生能力创建或复用一个「每周搜存维护」，北京时间每周一 04:00。任务正文为激活同一虚拟环境后进入 ~/qmt 执行 python3 -B maintenance/auto.py --run，按原维护器检查 PanSou 搜索源及已绑定的夸克 CLI，仅 notify=true 或未解决异常通知本人。回读 ID、启用状态、时区、下一次时间、正文及投递目标。无长期调度能力就明确提示手动模式，不虚报已创建。追更和预约按作品需要创建。安装结果按 deploy/AI.md 简短提示，附发剧名格式，不展示测试数字。
