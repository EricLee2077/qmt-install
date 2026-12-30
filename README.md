# QMT · 夸克影视工具箱

把片名发给云电脑上的 AI，Quark Media Toolkit 会搜索夸克分享、核对库存、优先选择 4K 并补齐缺集。支持电影、剧集、动漫和综艺，可预约、追更和整理中文字幕。

[功能介绍](FEATURES.md) · [安装指南](INSTALL.md) · [隐私说明](PRIVACY.md) · [常见问题](FAQ.md) · [下载 2.7.20 r1](https://github.com/EricLee2077/qmt-install/releases/tag/install-2.7.20-r1)

## 一句话安装

使用支持夸克官方 CLI、持久存储和密钥管理的专用 Linux 云电脑（AMD64 或 ARM64）。把这句话发给 AI：

```text
请按 https://github.com/EricLee2077/qmt-install/blob/main/INSTALL.md 一键部署 QMT，配置追更和每周维护，分别核实并报告软件安装、搜存和自动追更状态，仅在需要本人授权或遇到无法解决的阻碍时联系我。
```

按提示扫码登录夸克，通过平台密钥库提供 [TMDB 授权](https://www.themoviedb.org/settings/api)。外部字幕服务可选。

| AI 报告的状态 | 你可以做什么 |
| --- | --- |
| 软件安装完成 | QMT、PanSou 和夸克 CLI 已通过本机检查，仍需验证账号 |
| 搜存功能可用 | 夸克和 TMDB 均已验证，可以发片名手动搜存 |
| 自动追更可用 | 后台调度、消息投递及回执均已验证，可以预约和自动追更 |

> **扫码前请留意**　登录状态保存在云电脑上。授权核验会读取网盘根目录，默认保存路径不限制 CLI 的访问权限。需要隔离私人资料时，建议使用独立账号。

已有 2.7.19 用户请按[升级说明](FAQ.md#升级与恢复)原地升级，保留授权、库存和任务。

## 怎么发片名

每次发一部。**发送片名会尝试保存文件**，再次发送可主动检查更新。同名作品补充地区或年份，指定季度写清第几季。方括号内为可选项，发送时省略括号。

```text
[地区] [类型] 作品名称 [年份] [季度]
```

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
