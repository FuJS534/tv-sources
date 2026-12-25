# 小米电视 节目源（自动更新）

> 本仓库由 GitHub Actions **每天自动更新**，无需手动维护。

最后更新：**2026-12-25 23:37:24 UTC**

## 这是什么

小米电视（Android TV）看电视、综艺、少儿动画、动漫，最稳的做法是：

1. 装一个**空壳播放器**（TVBox / 影视仓 / OK影视 都一样）
2. 给它一个**接口配置地址**（节目源）
3. 源会失效，所以要让源**自动更新**——这就是本仓库干的事

## 节目源一览（按更新勤快程度排）

| 名称 | 最后更新 | ⭐ | 分类 | 说明 |
|---|---|---|---|---|
| [TVAPP（影视/直播/K歌 全覆盖，每天更新）](https://github.com/youhunwl/TVAPP) | 2026-12-24 | 32041 | 影视、综艺、动漫、少儿、电视直播、K歌 | APK 资源汇总 + TVBox/影视仓接口配置源，最后提交几乎每天都有 |
| [Tvbox-QingNing（影视仓接口与直播源，多仓）](https://github.com/Zhou-Li-Bin/Tvbox-QingNing) | 2026-12-24 | 2432 | 影视、综艺、动漫、直播源 | 单仓/多仓接口，含直播接口与配置线路 |
| [iptv-api（直播源自动采集/校验/测速）](https://github.com/Guovin/iptv-api) | 2026-10-14 | 26761 | 电视直播 | GitHub Actions 定时产出 M3U/TXT/API，自带测速校验 |
| [IPTV（直播源合集，月度更新）](https://github.com/dongyubin/IPTV) | 2026-12-11 | 4819 | 电视直播、体育 | 央视/卫视/地方台 M3U，含体育与 F1 直播源 |
| [fanmingming/live（每日更新 M3U 直播源）](https://github.com/fanmingming/live) | 2026-12-25 | 29231 | 电视直播 | 央视/卫视/地方/港澳台/国际，带 EPG，仓库每天都有提交 |
| [TVBoxOSC（开源空壳播放器）](https://github.com/j4Uq/TVBoxOSC) | 2026-11-12 | 18882 | 播放器 | 播放器本体，源靠上面的接口；播放器本身非常稳定 |

## 怎么在小米电视上用
**第一步：装播放器**

本仓库自带两个 TVBox 安装包（都已适配 32 位电视，小米电视 8GB 版可直接装）：

- 黑壳（推荐，兼容性最好）：`apk/TVBox-heike-armeabi-java.apk`
- 白壳（兼容安卓 4.x）：`apk/TVBox-baike-java.apk`

下载地址（把下面的地址复制到电视浏览器，或手机下载后用 U 盘/投送）：

- `https://raw.githubusercontent.com/FuJS534/tv-sources/main/apk/TVBox-heike-armeabi-java.apk`
- `https://raw.githubusercontent.com/FuJS534/tv-sources/main/apk/TVBox-baike-java.apk`

> 小米电视装 APK：设置 → 账号与安全 → 允许安装未知来源应用，然后用「野草助手」「小米投屏」或 U 盘安装。


**第二步：填接口地址**

TVBox / 影视仓：打开播放器 → 设置 → 配置地址，粘贴「接口配置」；
直播软件（酷9、TiviMate、APTV 等）：粘贴「直播源」。

**TVAPP（影视/直播/K歌 全覆盖，每天更新）**

- 该仓库是接口收集页，没有固定直链；进入上游 README 获取最新接口：
- 获取/使用说明：https://github.com/youhunwl/TVAPP#接口源-

**Tvbox-QingNing（影视仓接口与直播源，多仓）**

- 该仓库是接口收集页，没有固定直链；进入上游 README 获取最新接口：
- 获取/使用说明：https://github.com/Zhou-Li-Bin/Tvbox-QingNing#𝟬𝟱-单个接口分享链接

**iptv-api（直播源自动采集/校验/测速）**

- 直播源 M3U：`https://guovin.github.io/iptv-api/result.m3u`
- 直播源 TXT：`https://guovin.github.io/iptv-api/result.txt`
- 获取/使用说明：https://guovin.github.io/iptv-api/

**IPTV（直播源合集，月度更新）**

- 该仓库是接口收集页，没有固定直链；进入上游 README 获取最新接口：
- 获取/使用说明：https://github.com/dongyubin/IPTV#2026最全最新iptv电视直播源及工具

**fanmingming/live（每日更新 M3U 直播源）**

- 直播源 M3U：`https://raw.githubusercontent.com/fanmingming/live/main/tv/m3u/index.m3u`
- IPv6 专用 M3U：`https://raw.githubusercontent.com/fanmingming/live/main/tv/m3u/ipv6.m3u`
- 获取/使用说明：https://github.com/fanmingming/live

**第三步：自动更新（已经配好了）**

本仓库的 GitHub Actions 每天 **北京时间 04:00** 自动跑一次：

- 抓一遍上面几个上游仓库的最新状态
- 刷新 `sources.json` 和这份 README
- 有变化就自动提交（看提交记录里的 `chore: 自动更新节目源`）
- 「节目源一览」的顺序是按更新勤快程度人工排的，不按日期自动排

所以你在电视上填的接口地址**不用改**，源换了你这边自动跟着换。

想立刻更新一次：打开仓库的 **Actions** → 「每日自动更新节目源」→ Run workflow。

## 分类速查

| 想看 | 用哪类 |
|---|---|
| 电视剧 / 电影 | 影视类接口源 |
| 综艺节目 | 影视类接口源（一般内置综艺分类）|
| 少儿动画 | 影视类接口源 + 教育学习类 APK（儿歌多多 PV、宝宝趣学 等）|
| 动漫（日漫/国漫）| 影视类接口源 + 囧次元 TV 版 |
| 电视直播（央视/卫视）| 电视直播类直播源（fanmingming/live / iptv-api / dongyubin/IPTV）|

## 提醒

- 节目源会因为上游失效而失效，**越勤更新的源越靠谱**，这就是本仓库按更新时间排序的原因。
- 部分 APK 来源不明，装之前自行判断，介意就别装。
- 本仓库只做索引，不存放任何视频内容。
