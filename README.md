# 小米电视 节目源（自动更新）

> 本仓库由 GitHub Actions **每天自动更新**，无需手动维护。

最后更新：**2026-12-16 (初始版本，后续由 Actions 自动刷新)**

## 这是什么

小米电视（Android TV）看电视、综艺、少儿动画、动漫，最稳的做法是：

1. 装一个**空壳播放器**（TVBox / 影视仓 / OK影视 都一样）
2. 给它一个**接口配置地址**（节目源）
3. 源会失效，所以要让源**自动更新**——这就是本仓库干的事

## 节目源一览（按更新勤快程度排）

| 名称 | 最后更新 | ⭐ | 分类 | 说明 |
|---|---|---|---|---|
| [TVAPP（影视/直播/K歌 全覆盖，每天更新）](https://github.com/youhunwl/TVAPP) | 2026-12-15 | 31214 | 影视、综艺、动漫、少儿、电视直播、K歌 | APK 资源汇总 + TVBox/影视仓接口配置源，最后提交几乎每天都有 |
| [Tvbox-QingNing（影视仓接口与直播源，多仓）](https://github.com/Zhou-Li-Bin/Tvbox-QingNing) | 2026-12-13 | 2372 | 影视、综艺、动漫、直播源 | 单仓/多仓接口，含直播接口与配置线路 |
| [iptv-api（直播源自动采集/校验/测速）](https://github.com/Guovin/iptv-api) | 2026-10-14 | 26650 | 电视直播 | GitHub Actions 定时产出 M3U/TXT/API，自带测速校验 |
| [IPTV（直播源合集，月度更新）](https://github.com/dongyubin/IPTV) | 2026-12-11 | 4788 | 电视直播、体育 | 央视/卫视/地方台 M3U，含体育与 F1 直播源 |
| [TVBoxOSC（开源空壳播放器）](https://github.com/j4Uq/TVBoxOSC) | 2026-11-12 | 18764 | 播放器 | 播放器本体，源靠上面的接口；播放器本身非常稳定 |

## 怎么在小米电视上用

**第一步：装播放器**

- 推荐 `TVBoxOSC`（开源空壳，长期稳定）或影视仓 / OK影视
- 下载后传进电视安装（或用「野草助手」「应用管家」这类工具直接推到电视）

**第二步：填接口地址**

打开播放器 → 设置 → 配置地址，把下面任意一个地址粘进去：

- TVAPP（影视/直播/K歌 全覆盖，每天更新）：`https://raw.githubusercontent.com/youhunwl/TVAPP/main/`
- Tvbox-QingNing（影视仓接口与直播源，多仓）：`https://raw.githubusercontent.com/Zhou-Li-Bin/Tvbox-QingNing/main/`
- iptv-api（直播源自动采集/校验/测速）：`https://raw.githubusercontent.com/Guovin/iptv-api/main/`
- IPTV（直播源合集，月度更新）：`https://raw.githubusercontent.com/dongyubin/IPTV/main/`

> 具体文件名（如 `接口源/xxx.json`）请到对应仓库里点进去复制完整链接。

**第三步：让它自动更新**

把本仓库 Fork 一份，然后在你自己仓库的 **Actions** 页面开启 workflow，
它就会每天自动帮你查一遍上游有没有更新，并刷新这个列表。

## 分类速查

| 想看 | 用哪类 |
|---|---|
| 电视剧 / 电影 | 影视类接口源 |
| 综艺节目 | 影视类接口源（一般内置综艺分类）|
| 少儿动画 | 影视类接口源 + 教育学习类 APK（儿歌多多 PV、宝宝趣学 等）|
| 动漫（日漫/国漫）| 影视类接口源 + 囧次元 TV 版 |
| 电视直播（央视/卫视）| 电视直播类直播源（iptv-api / dongyubin/IPTV）|

## 提醒

- 节目源会因为上游失效而失效，**越勤更新的源越靠谱**，这就是本仓库按更新时间排序的原因。
- 部分 APK 来源不明，装之前自行判断，介意就别装。
- 本仓库只做索引，不存放任何视频内容。
