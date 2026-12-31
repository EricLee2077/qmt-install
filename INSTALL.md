# QMT 2.7.22 r1 · AI 安装指南

**只报告已验证的状态。** 未验证写「待验证」，失败说明原因。安装脚本退出成功或 `doctor --quick` 返回 `ok=true`，都不能证明账号授权或自动追更可用。

已有 2.7.19、2.7.20 或 2.7.21 请走[原地升级](FAQ.md#升级与恢复)。

直接执行下方安装脚本一次，按输出处理授权。无需另跑回归测试或重复安装依赖。

## 1. 软件安装完成

使用专用 Linux（至少 2560 MiB，推荐 3 GiB 以上）AMD64 或 ARM64、持久 HOME 和同一用户。阅读并保留[许可证](LICENSE)。先核对已有部署和任务，不覆盖、不重复创建、不清场、不真实转存。

官方 Rust 版使用 PANSOU_LOCAL_TEST=1 限定回环，本机请求具有管理权限。仅适用于可信单用户机器，禁止共享主机、账号插件和端口转发。确认防火墙隔离外部入站连接（含随机端口），关闭自动端口转发。无法确认就停止。安装器不配置防火墙。

检查 Bash、curl、Python 3.9+、flock、diff、cmp 和 sha256sum。仅在获准时补依赖。脚本可通过非交互 apt 补齐 Node.js、ps、bsdtar 和 venv，其他环境需预装。

在同一终端一次执行整段。网络中断可重跑。校验失败、文件冲突或主动停机时先排查，禁止强制覆盖。

~~~bash
set -eu
entry=$(mktemp)
trap 'rm -f "$entry"' EXIT
curl -qfsSL --proto '=https' --connect-timeout 10 --max-time 60 https://raw.githubusercontent.com/EricLee2077/qmt-install/install-2.7.22-r1/bootstrap.sh -o "$entry"
echo "87d5616307cfbcc3ff0219bc96cec7f8e27e93e8bcbc3b0b350ee40638c2f4f0  $entry" | sha256sum -c -
bash "$entry" --private-network
~~~

**通过条件**　脚本正常退出，快速检查通过，QMT 版本为 2.7.22，PanSou 健康，官方 CLI 校验通过。此时仅可报告软件安装完成。

## 2. 搜存功能可用

新终端先进入安装环境，后台任务沿用相同用户、虚拟环境和密钥。凭据只通过平台密钥库注入，不写入聊天、日志、仓库或任务正文。

~~~sh
. "$HOME/.venvs/qmt/bin/activate"
cd "$HOME/.local/share/qmt-install-2.7.22-r1/QMT-2.7.22"
~~~

- **夸克**　按 `~/.agents/skills/quarkclouddrive/` 下的 `SKILL.md` 和 `references/auth.md` 核对平台与登录状态。用 Node 调用 `scripts/quark-drive.cjs`，未授权时仅向本人展示官方登录入口。遇到 `-104` 停止，禁止伪装平台或索取 Cookie。
- **TMDB**　复用 `TMDB_API_KEY` 或 `TMDB_READ_ACCESS_TOKEN`。缺失时引导本人[注册](https://www.themoviedb.org/signup)并[申请授权](https://www.themoviedb.org/settings/api)。可选的 `SUBDL_API_KEY`、`OPENSUBTITLES_API_KEY` 缺失时跳过。
- **CLI 更新**　仅在官方登录生成的 codex、cursor、deepseek 或 antigravity 子目录有 config.json 时，以真实目录名为 `auth` 执行 `python3 -B deploy/quark_cli.py --activate "$auth"`。成功后持久设置 `QMT_QUARK_CLI` 为 `$HOME/qmt-runtime/quark/current/scripts/quark-drive.cjs` 的展开路径。失败保留已验证原 CLI，单独说明自动更新未启用。

~~~sh
cd "$HOME/qmt"
python3 -B -m qmt --version
python3 -B -m qmt ops doctor --quick
python3 -B maintenance/auto.py --preview
~~~

**通过条件**　在第 1 步基础上，本机快检通过，实际使用的夸克 CLI 执行 `browse --parent-fid 0` 业务成功且不展示文件列表，TMDB 只读查询电影 597 返回 ID 597。缺任一项不得报告搜存可用。维护预览单独判定。

## 3. 自动追更可用

持久引用解压目录的 `deploy/AI.md` 和 `deploy/schedule.md`，确认新会话可用。分别核实追更和每周维护，按实际结果报告。

- **追更**　搜存可用，后台可访问同一环境，平台可创建、读取、更新和删除长期任务，消息能投递到目标会话并取得真实回执。用已有可核实记录或实际回执确认。全部满足才报告自动追更可用，按作品需要建立任务。仅通过前两步时，只承诺手动搜存。
- **每周维护**　预览通过后，创建或复用「每周搜存维护」，北京时间每周一 04:00。激活同一虚拟环境，进入 `~/qmt` 执行 `python3 -B maintenance/auto.py --run`。回读任务 ID、启用状态、时区、下次执行时间、正文和投递目标。仅 `notify=true` 或有未解决异常时通知。维护任务建成不能证明追更可用。

按 `deploy/AI.md` 简短回复三个状态和待办。搜存通过后附发片名格式，不展示测试数字。
