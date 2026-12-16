#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
每日自动更新节目源。

原理：通过 GitHub API 读取几个活跃的上游仓库的最新状态，
把「节目源接口 / 直播源」收集到 sources.json，并刷新 README。

为什么不直接把上游的接口地址写死？
  因为接口地址会变。这个脚本只记录「去哪里拿」，也就是上游仓库名 + 分支，
  再由 TVBox 直接读取上游 raw 地址，上游一更新，我们这里自动跟着变。
"""

import json
import os
import sys
import time
import urllib.request
import urllib.error

# ============================================================
# 上游项目列表：按「更新勤快程度」排序（越靠前越勤）
# 想加新的源，就在这里加一条即可。
# ============================================================
UPSTREAMS = [
    {
        "name": "TVAPP（影视/直播/K歌 全覆盖，每天更新）",
        "repo": "youhunwl/TVAPP",
        "branch": "main",
        "category": ["影视", "综艺", "动漫", "少儿", "电视直播", "K歌"],
        "note": "APK 资源汇总 + TVBox/影视仓接口配置源，最后提交几乎每天都有",
    },
    {
        "name": "Tvbox-QingNing（影视仓接口与直播源，多仓）",
        "repo": "Zhou-Li-Bin/Tvbox-QingNing",
        "branch": "main",
        "category": ["影视", "综艺", "动漫", "直播源"],
        "note": "单仓/多仓接口，含直播接口与配置线路",
    },
    {
        "name": "iptv-api（直播源自动采集/校验/测速）",
        "repo": "Guovin/iptv-api",
        "branch": "main",
        "category": ["电视直播"],
        "note": "GitHub Actions 定时产出 M3U/TXT/API，自带测速校验",
    },
    {
        "name": "IPTV（直播源合集，月度更新）",
        "repo": "dongyubin/IPTV",
        "branch": "main",
        "category": ["电视直播", "体育"],
        "note": "央视/卫视/地方台 M3U，含体育与 F1 直播源",
    },
    {
        "name": "TVBoxOSC（开源空壳播放器）",
        "repo": "j4Uq/TVBoxOSC",
        "branch": "main",
        "category": ["播放器"],
        "note": "播放器本体，源靠上面的接口；播放器本身非常稳定",
    },
]


def fetch_json(url, timeout=20):
    """带重试的 GET，返回解析后的 JSON；失败返回 None。"""
    headers = {
        "User-Agent": "tv-sources-bot/1.0",
        "Accept": "application/vnd.github+json",
    }
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            # 403 多半是限流，等一会儿再试
            if e.code in (403, 429):
                time.sleep(2 * (attempt + 1))
                continue
            print(f"  [warn] {url} -> HTTP {e.code}", file=sys.stderr)
            return None
        except Exception as e:
            print(f"  [warn] {url} -> {e}", file=sys.stderr)
            time.sleep(2 * (attempt + 1))
    return None


def repo_info(repo):
    return fetch_json(f"https://api.github.com/repos/{repo}")


def latest_commit(repo, branch):
    data = fetch_json(f"https://api.github.com/repos/{repo}/commits/{branch}")
    if not data:
        return None
    c = data.get("commit", {})
    return {
        "sha": (data.get("sha") or "")[:7],
        "date": (c.get("committer", {}).get("date") or "")[:10],
        "message": (c.get("message") or "").splitlines()[0][:80],
    }


def raw_url(repo, branch, path=""):
    base = f"https://raw.githubusercontent.com/{repo}/{branch}"
    return f"{base}/{path.lstrip('/')}" if path else base


def build():
    sources = []
    for up in UPSTREAMS:
        print(f"抓取 {up['repo']} ...")
        info = repo_info(up["repo"])
        commit = latest_commit(up["repo"], up["branch"])

        pushed = (info.get("pushed_at") or "")[:10] if info else ""
        stars = info.get("stargazers_count") if info else None
        desc = (info.get("description") or "").strip() if info else ""

        entry = {
            "name": up["name"],
            "repo": up["repo"],
            "branch": up["branch"],
            "category": up["category"],
            "note": up["note"],
            "stars": stars,
            "pushed_at": pushed,
            "last_commit": commit,
            "homepage": info.get("homepage") if info else None,
            "upstream": f"https://github.com/{up['repo']}",
            "raw_base": raw_url(up["repo"], up["branch"]),
            "description": desc[:200],
        }
        sources.append(entry)
        print(f"  → {pushed or '未知'} | ★{stars or 0}")

    out = {
        "generated_at": time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime()),
        "note": "本文件由 GitHub Actions 每日自动生成，请勿手工编辑。",
        "usage": {
            "怎么用": "小米电视装 TVBox / 影视仓 等空壳播放器，把 sources.json 里的 raw_base 拼上具体接口路径，填进播放器的『配置地址』即可。",
            "更新": "sources.json 里的 pushed_at 就是上游最后更新时间，越新的越活跃。",
        },
        "sources": sources,
    }
    return out


def render_readme(data):
    lines = []
    lines.append("# 小米电视 节目源（自动更新）")
    lines.append("")
    lines.append("> 本仓库由 GitHub Actions **每天自动更新**，无需手动维护。")
    lines.append("")
    lines.append(f"最后更新：**{data['generated_at']}**")
    lines.append("")
    lines.append("## 这是什么")
    lines.append("")
    lines.append("小米电视（Android TV）看电视、综艺、少儿动画、动漫，最稳的做法是：")
    lines.append("")
    lines.append("1. 装一个**空壳播放器**（TVBox / 影视仓 / OK影视 都一样）")
    lines.append("2. 给它一个**接口配置地址**（节目源）")
    lines.append("3. 源会失效，所以要让源**自动更新**——这就是本仓库干的事")
    lines.append("")
    lines.append("## 节目源一览（按更新勤快程度排）")
    lines.append("")
    lines.append("| 名称 | 最后更新 | ⭐ | 分类 | 说明 |")
    lines.append("|---|---|---|---|---|")
    for s in data["sources"]:
        cat = "、".join(s["category"])
        lines.append(
            f"| [{s['name']}]({s['upstream']}) | {s['pushed_at'] or '—'} | "
            f"{s['stars'] or '—'} | {cat} | {s['note']} |"
        )
    lines.append("")
    lines.append("## 怎么在小米电视上用")
    lines.append("**第一步：装播放器**")
    lines.append("")
    lines.append("本仓库自带两个 TVBox 安装包（都已适配 32 位电视，小米电视 8GB 版可直接装）：")
    lines.append("")
    lines.append("- 黑壳（推荐，兼容性最好）：`apk/TVBox-heike-armeabi-java.apk`")
    lines.append("- 白壳（兼容安卓 4.x）：`apk/TVBox-baike-java.apk`")
    lines.append("")
    lines.append("下载地址（把下面的地址复制到电视浏览器，或手机下载后用 U 盘/投送）：")
    lines.append("")
    lines.append("- `https://raw.githubusercontent.com/FuJS534/tv-sources/main/apk/TVBox-heike-armeabi-java.apk`")
    lines.append("- `https://raw.githubusercontent.com/FuJS534/tv-sources/main/apk/TVBox-baike-java.apk`")
    lines.append("")
    lines.append("> 小米电视装 APK：设置 → 账号与安全 → 允许安装未知来源应用，然后用「野草助手」「小米投屏」或 U 盘安装。")
    lines.append("")
    lines.append("")
    lines.append("**第二步：填接口地址**")
    lines.append("")
    lines.append("打开播放器 → 设置 → 配置地址，把下面任意一个地址粘进去：")
    lines.append("")
    for s in data["sources"]:
        if "播放器" in s["category"]:
            continue
        lines.append(f"- {s['name']}：`{s['raw_base']}/`")
    lines.append("")
    lines.append("> 具体文件名（如 `接口源/xxx.json`）请到对应仓库里点进去复制完整链接。")
    lines.append("")
    lines.append("**第三步：自动更新（已经配好了）**")
    lines.append("")
    lines.append("本仓库的 GitHub Actions 每天 **北京时间 04:00** 自动跑一次：")
    lines.append("")
    lines.append("- 抓一遍上面几个上游仓库的最新状态")
    lines.append("- 刷新 `sources.json` 和这份 README")
    lines.append("- 有变化就自动提交（看提交记录里的 `chore: 自动更新节目源`）")
    lines.append("")
    lines.append("所以你在电视上填的接口地址**不用改**，源换了你这边自动跟着换。")
    lines.append("")
    lines.append("想立刻更新一次：打开仓库的 **Actions** → 「每日自动更新节目源」→ Run workflow。")
    lines.append("")
    lines.append("## 分类速查")
    lines.append("")
    lines.append("| 想看 | 用哪类 |")
    lines.append("|---|---|")
    lines.append("| 电视剧 / 电影 | 影视类接口源 |")
    lines.append("| 综艺节目 | 影视类接口源（一般内置综艺分类）|")
    lines.append("| 少儿动画 | 影视类接口源 + 教育学习类 APK（儿歌多多 PV、宝宝趣学 等）|")
    lines.append("| 动漫（日漫/国漫）| 影视类接口源 + 囧次元 TV 版 |")
    lines.append("| 电视直播（央视/卫视）| 电视直播类直播源（iptv-api / dongyubin/IPTV）|")
    lines.append("")
    lines.append("## 提醒")
    lines.append("")
    lines.append("- 节目源会因为上游失效而失效，**越勤更新的源越靠谱**，这就是本仓库按更新时间排序的原因。")
    lines.append("- 部分 APK 来源不明，装之前自行判断，介意就别装。")
    lines.append("- 本仓库只做索引，不存放任何视频内容。")
    lines.append("")
    return "\n".join(lines)


def load_previous(root):
    """读上一次生成的 sources.json，作为限流时的兜底数据。"""
    path = os.path.join(root, "sources.json")
    if not os.path.exists(path):
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            old = json.load(f)
        return {s["repo"]: s for s in old.get("sources", [])}
    except Exception:
        return {}


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)

    prev = load_previous(root)
    data = build()

    # GitHub API 限流/失败时，用上次的数据补上，避免把好的数据冲掉
    missing = 0
    for s in data["sources"]:
        if not s.get("pushed_at") and s["repo"] in prev:
            old = prev[s["repo"]]
            s["pushed_at"] = old.get("pushed_at", "")
            s["stars"] = old.get("stars")
            s["last_commit"] = old.get("last_commit")
            s["description"] = old.get("description", "")
            s["_stale"] = True
            missing += 1

    fetched = len(data["sources"]) - missing
    print(f"  → 成功抓取 {fetched} 个，沿用旧数据 {missing} 个")

    if fetched == 0:
        print("全部失败（可能是限流），保留原有 sources.json 不动。")
        return 0

    with open(os.path.join(root, "sources.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    with open(os.path.join(root, "README.md"), "w", encoding="utf-8") as f:
        f.write(render_readme(data))

    print(f"完成：{len(data['sources'])} 个源已写入 sources.json / README.md")


if __name__ == "__main__":
    main()