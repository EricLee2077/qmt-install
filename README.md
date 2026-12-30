# QMT · 夸克影视工具箱

Quark Media Toolkit 运行在 Linux 云电脑上。把片名发给 AI，QMT 会查找可用的夸克分享，核对网盘库存，保存缺少的影片或集数。连载作品可以按播出进度追更。

[功能介绍](FEATURES.md) · [安装指南](INSTALL.md) · [隐私说明](PRIVACY.md) · [常见问题](FAQ.md) · [下载 2.7.19](https://github.com/EricLee2077/qmt-install/releases/tag/install-2.7.19-r7)

## 功能概览

| 功能 | 处理方式 |
| --- | --- |
| 作品识别 | 区分电影、剧集、动漫和综艺，遇到同名或季度歧义时请你确认 |
| 搜索与画质 | 并行读取多个分享，逐集择优，优先 4K，也可跨分享补齐 |
| 网盘整理 | 按作品和季度归档，整理文件名，回读核对入库结果 |
| 中文字幕 | 保存配套字幕，可选外部补找、繁转简和双语样式处理 |
| 预约与追更 | 未播先预约，当批收齐后核实下一批排期 |
| 每周维护 | 复测搜索源，检查已绑定的夸克 CLI 更新 |

## 安装

准备一台能执行命令、持久保存文件并安全管理密钥的 Linux 云电脑（AMD64 或 ARM64）。平台需支持夸克官方 CLI。自动追更还需要后台运行、定时任务和消息回执。

> **扫码前请留意**　登录状态会保存在云电脑上。安装时会读取网盘根目录列表。默认保存路径不能限制 CLI 的访问权限。需要隔离私人资料时，建议使用独立账号。[了解数据去向](PRIVACY.md)

把下面这句话发给云电脑上的 AI，按提示扫码登录夸克，并通过平台密钥库提供 [TMDB 授权](https://www.themoviedb.org/settings/api)。

```text
请按 https://github.com/EricLee2077/qmt-install/blob/main/INSTALL.md 安装 QMT、PanSou 和夸克官方 CLI，配置追更和每周维护并自检，需要我授权时再提醒我。
```

## 使用

每次发一部。只写片名即可，同名作品补充地区或年份，指定季度时写清第几季。

```text
[地区] [类型] 作品名称 [年份] [季度]
```

方括号表示可选项，发送时省略括号。**发送片名会尝试保存文件**，再次发送可主动检查更新。只想看说明，发送「使用帮助」。

## 文件管理

默认保存在网盘的「来自：分享」下，分为电影、剧集、动漫和综艺。已有同名目录可能被复用。完结收尾保留视频和字幕。

**主动清场会把目标作品目录整体移到「待删除」**，包括手动放入的文件。停用或卸载时无需清场。

## 使用与维护

QMT 个人非商业使用免费。云电脑、AI 调用、网盘和字幕服务可能另计费用。

[画质与字幕](FAQ.md#画质与字幕) · [升级与恢复](FAQ.md#升级与恢复) · [停用与卸载](FAQ.md#停用与卸载) · [反馈问题](https://github.com/EricLee2077/qmt-install/issues/new/choose)

## 致谢与许可

网盘搜索由 [fish2018](https://github.com/fish2018) 开发的 [PanSou](https://github.com/fish2018/pansou) 提供。感谢原作者和贡献者。Copyright (c) 2025 fish2018 · [MIT License](PanSou-LICENSE.txt)。

QMT 是独立第三方项目，与夸克网盘没有官方隶属关系。PanSou、夸克官方 CLI 和 OpenCC 适用各自的许可与条款。[TVmaze](https://www.tvmaze.com/api) 数据按 CC BY-SA 使用。This product uses the TMDB API but is not endorsed or certified by TMDB.

© 2026 EricLee2077。个人可免费使用、学习和修改。未经事先书面授权，禁止商业使用及二次分发。请仅处理有权访问和保存的内容，重要文件另行备份。[完整许可与免责声明](LICENSE)
