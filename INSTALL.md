# Quark Media Toolkit（QMT）· 夸克影视工具箱 · 云电脑 AI 安装流程

适用于全新 Linux AMD64 或 ARM64 单用户持久环境。先核对同一 HOME、后台进程、凭据安全注入和平台能力。已有安装或维护任务需先核对归属，不覆盖、不重复创建。不要导入他人配置。仅访问授权数据，不清场、不真实转存。

安装前请阅读[个人非商业使用许可证](LICENSE)。未经 EricLee2077 事先书面授权，禁止商业使用和二次分发。保留解压目录中的 LICENSE。

## 1. 检查环境

- 在下载前检查 curl、sha256sum、cmp、Python 3.9+ 和 venv。运行还需 Node.js（建议 22）、ps 和 bsdtar。
- Debian 系列可按需安装 curl、coreutils、diffutils、python3、python3-venv、nodejs、procps 和 libarchive-tools。
- 核实外部无法访问服务端口。PanSou 可能通配监听且未启用认证，禁止公网映射或自动转发。无法隔离时只做预检。

## 2. 下载并校验

在独立持久目录执行。从同一发布标签读取校验值和安装包，校验失败立即停止。保留解压目录供后续会话读取。

~~~sh
set -eu
mkdir -p "$HOME/.local/share"
cd "$(mktemp -d "$HOME/.local/share/qmt-kit.XXXXXXXX")"
curl -fsSLO https://raw.githubusercontent.com/EricLee2077/qmt-install/install-2.7.19-r6/SHA256SUMS
curl -fsSLO https://github.com/EricLee2077/qmt-install/releases/download/install-2.7.19-r6/QMT-2.7.19.zip
sha256sum -c SHA256SUMS
python3 -m zipfile -e QMT-2.7.19.zip .
cd QMT-2.7.19
~~~

## 3. 安装

搜索服务采用 [fish2018 的 PanSou](https://github.com/fish2018/pansou)，Copyright (c) 2025 fish2018。请保留随包提供的 [MIT 许可证原文](PanSou-LICENSE.txt)。安装后将其放在 PanSou 程序旁，已有不同许可文件时保留原件并报告差异。

从解压根目录执行。以下各段沿用同一 Shell，遇错停止。

~~~sh
python3 -m venv "$HOME/.venvs/qmt"
. "$HOME/.venvs/qmt/bin/activate"
python3 -m pip install opencc-python-reimplemented==0.1.7
python3 -B deploy/install.py --check
sh install.sh --test
python3 -B deploy/quark_cli.py
python3 -B deploy/install.py --private-network
if [ ! -e "$HOME/pansou/LICENSE" ] && [ ! -L "$HOME/pansou/LICENSE" ]; then
  cp -n PanSou-LICENSE.txt "$HOME/pansou/LICENSE"
fi
cmp PanSou-LICENSE.txt "$HOME/pansou/LICENSE"
~~~

后续所有会话和定时任务沿用该虚拟环境、HOME 与安全变量。PanSou 默认 8888，使用 python3 -B "$HOME/pansou/manage.py" 配合 status、start、restart、stop 管理。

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
