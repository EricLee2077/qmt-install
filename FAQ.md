# 常见问题

[返回首页](README.md) · [数据与隐私](PRIVACY.md)

## 安装与费用

**要准备哪些账号？** 使用本人的夸克账号和 TMDB 授权。公开包可以匿名下载。字幕服务可选。AI 调用、云电脑、网盘容量及外部服务按各自套餐计费，后台追更和维护也可能消耗额度。

**云电脑能运行 Linux 就够了吗？** 还要支持官方 CLI。遇到 `-104` 表示当前环境未获识别，应先确认平台兼容性。没有长期调度能力时，可以在授权和基础检查通过后手动搜存。

## 画质与字幕

**可以指定画质吗？** 2.7.22 没有用户自定义画质开关。默认优先 4K，找不到合适版本时可使用 1080P 等资源。文件标记可能与实际编码有差异，不能保证一定搜齐或找到最高画质。

**为什么播放器没有显示字幕？** 先查看「字幕文件」目录，再在播放器中手动选择当前集。播放器对样式、自动匹配和加载的支持各异。不同发行版本的时间轴可能不一致。

## 追更与通知

**为什么定时任务显示周期执行？** 平台负责按周期唤醒，QMT 根据实际检查时间决定是否搜索。提前唤醒可能静默返回。云电脑休眠、额度耗尽、授权失效和排期变化都可能影响追更。

## 每周维护会更新什么？

全新安装的 Linux 服务只检查 PanSou 官方主分支成功构建。新程序使用独立端口和缓存对照近期搜索，至少两份有效样本通过才能切换。程序更新当周沿用原搜索源。保留一个回退版本。旧部署缺少安装来源标记时保持原程序。

夸克 CLI 从官方接口读取版本。新版本的两个脚本必须匹配 QMT 公开仓库的 quark-builds.json，经普通命令及复用会话只读验证后才启用。未知构建先保留原版。维护会访问 GitHub、官方服务及近期作品对应的搜索源，使用已授权的账号核验，不转存文件。

## 夸克 CLI 兼容清单

北京时间每周日 04:00，GitHub Actions 从夸克官方入口核对版本和两份脚本的 SHA-256。已收录版本一致就结束。新版本由 AMD64 和 ARM64 各自下载，使用固定的 QMT 2.7.22 安装包在断网环境检查命令入口、会话复用、分享分页与字幕接口。网盘响应由测试数据模拟，验证机不需要登录。

两个架构都通过后，独立发布作业重新下载并比对结果，只追加 [兼容清单](quark-builds.json)。下载失败、同版本内容变化或结果不一致时保留原清单。云电脑仍在每周维护时使用已有授权做只读核验，通过后才切换。兼容检查无法代替上游签名或真实账号验证。

维护者可在 [Actions](https://github.com/EricLee2077/qmt-install/actions/workflows/quark.yml) 手动运行完整复验。若 GitHub 因公开仓库长期无活动暂停计划，请在该页面重新启用。

## 升级与恢复

先在 `~/qmt` 运行 `python3 -B -m qmt --version`。安装包的 r 编号表示分发修订，同为 2.7.22 时无需升级程序。

从公开 2.7.19、2.7.20 或 2.7.21 升至 2.7.22 时，确认是安装器管理的旧版本、无在途操作或未决写入，记录已有任务和绑定。使用同一用户、HOME、密钥和数据目录。不清场，不重复创建任务。校验或快速检查失败立即停止。

~~~bash
set -eu
umask 077
. "$HOME/.venvs/qmt/bin/activate"
cd "$(mktemp -d "$HOME/.local/share/qmt-kit.XXXXXXXX")"
tag=install-2.7.22-r1
curl -qfsSLO --proto '=https' "https://raw.githubusercontent.com/EricLee2077/qmt-install/$tag/SHA256SUMS"
curl -qfsSLO --proto '=https' "https://github.com/EricLee2077/qmt-install/releases/download/$tag/QMT-2.7.22.zip"
grep -Ex '[0-9a-f]{64}  QMT-2\.7\.22\.zip' SHA256SUMS > expected
sha256sum -c expected
python3 -I -m zipfile -e QMT-2.7.22.zip .
cd QMT-2.7.22
sh install.sh --check
sh install.sh --upgrade
~~~

保留解压目录并记录路径。原有平台执行规则保持不变。

切换后核对版本、`python3 -B -m qmt ops doctor --quick`、通知和任务绑定。若有兼容的上一版且需要退回，在安装包目录执行 `sh install.sh --rollback`。原地升级保留原 PanSou，只有全新安装使用 Rust 版。此操作只切换程序，不能撤销网盘操作、平台任务或恢复旧数据。没有可用上一版时保留现场，先查明原因。

## 停用与卸载

1. **暂停**　停用本项目的追更、预约和每周维护任务。等在途操作结束后，用 `python3 -B "$HOME/pansou/manage.py" stop` 停止本次部署专用的 PanSou。共享服务先核对其他使用者。
2. **解除授权**　按当前夸克官方 CLI 的授权指引使用 `unauthorize`，完成本人确认并核对结果。移除平台密钥库和环境中本项目专用的凭据。其他工具共用登录时先确认影响。
3. **卸载**　删除已核对的项目任务和平台执行说明。按下表检查实际路径及符号链接，只移除确认由本次部署独占的文件。保留网盘文件，勿执行清场。
4. **复查**　确认任务不再触发、专用进程已停止、授权已撤销。聊天、日志和快照按平台设置另行管理。

| 默认位置 | 内容 |
| --- | --- |
| `~/qmt`、`~/.qmt-releases` | 程序入口及版本目录 |
| `~/.local/share/qmt` | 库存状态、缓存、通知和维护样本，使用过 QMT2_DATA 时核对实际路径 |
| `~/pansou` | 搜索服务、配置、日志与缓存 |
| `~/.config/pansou-maintenance.json`、`~/.local/share/pansou-maintenance` | 维护配置和恢复状态 |
| `~/qmt-runtime/quark`、`~/.agents/skills/quarkclouddrive` | CLI 运行副本与官方组件，可能与其他工具共用 |
| `~/.venvs/qmt`、`~/.local/share/qmt-install-2.7.22-r1`、`~/.local/share/qmt-install-2.7.20-r2`、`~/.local/share/qmt-install-2.7.19-r7`、`~/.local/share/qmt-kit.*` | 虚拟环境与安装资料，逐项核对，勿批量删除 |
