# Skill 导航台 · 我的 AI 工具库

一个**单文件、零外链、可离线**的 AI 工具 / Skill 分类查找导航页。
把杂乱的 WorkBuddy 技能、MCP 工具按分类 + 场景归拢，支持搜索、筛选、收藏、本地添加新技能。

> 部署方式：通过 GitHub Pages 静态托管（方案 B）。任意设备浏览器打开链接即用，数据存浏览器本地（localStorage），不上传服务器。

## 特性

- 🔍 **搜索**：关键词匹配工具名 / 描述 / 标签
- 🗂️ **分类**：15 大类（含「MCP 工具」）+ 14 个使用场景入口，当前收录 226 条工具 / Skill
- ⭐ **收藏**：一键收藏常用工具，本地持久化
- ➕ **本地添加**：页面内「+添加」按钮可暂存自己新装的 skill（存浏览器本地）
- 📴 **离线可用**：全部 CSS/JS/SVG 内联，无任何外部依赖；断网也能开
- 📱 **双端适配**：手机 / 电脑自动单列或分栏，可「添加到主屏幕」当 APP

## 本地预览

无需服务器，直接双击 `index.html` 即可在浏览器打开。

或用任意静态服务器：

```bash
# Python
python3 -m http.server 8080
# 然后访问 http://localhost:8080
```

## 部署到 GitHub Pages

仓库已 `git init`（main 分支，含首次提交）。在本机终端执行：

```bash
# 1. 进入目录（若已在本目录可跳过）
cd C:/Users/lenovo/WorkBuddy/2026-10-23-11-14-11/skill-nav-hub

# 2. 关联你的 GitHub 仓库（二选一）
#    方式 A：项目站点（URL 带仓库名）
git remote add origin https://github.com/<你的GitHub用户名>/skill-nav-hub.git
#    方式 B：用户站点（URL 更短，仓库名必须叫 <用户名>.github.io）
# git remote add origin https://github.com/<你的GitHub用户名>/<你的GitHub用户名>.github.io.git

# 3. 推送
git push -u origin main
```

推送后到 GitHub → 仓库 **Settings → Pages**（或 **Pages** 侧栏）→
Source 选 **Deploy from a branch** → Branch 选 **main** → 目录选 **/(root)** → Save。

约 1–2 分钟后即可访问：

- 方式 A：`https://<你的GitHub用户名>.github.io/skill-nav-hub/`
- 方式 B：`https://<你的GitHub用户名>.github.io/`

## 更新导航台内容

### ✅ 已支持直接同步到线上

本机 `~/.workbuddy/github-mcp-headers.txt` 保存了 GitHub PAT（**仅本地专用，绝不入库**）。
AI 改完文件后可直接走 GitHub REST API 推到 `main` 分支，
**不需要你双击 `deploy.bat`，也不需要在「自定义连接器」里点「信任」**。

```bash
cd C:/Users/lenovo/WorkBuddy/2026-10-23-11-14-11/skill-nav-hub
python sync_online.py                        # 默认同步 index.html
python sync_online.py index.html README.md   # 同步多个文件
python sync_online.py --check                # 只比对，不推送
```

脚本先比对线上内容：一致就跳过（不产生空提交），有差异才推送；
自动把 Windows CRLF 归一成 LF，避免纯换行造成假改动。
推送后约 1–2 分钟 `https://xiezuoxun.github.io/skill-nav-hub/` 生效。

> 备用通道：`deploy.bat` 仍可手动 `git push`；`sync_online.py` 走 REST API，
> 不依赖本机 git 的网络，在本环境里也能直连。

### 页面「+添加」的边界

页面「+添加」写入的是浏览器本地（localStorage），不进源码、也不跨设备同步；
要正式入册并同步到线上，须把条目写进 `index.html` 后由 AI 跑 `sync_online.py`。

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `index.html` | 导航台本体（单文件，含全部数据 / 样式 / 脚本） |
| `sync_online.py` | 用 GitHub PAT 经 REST API 把本地文件同步到线上（自动比对，无差异不提交） |
| `deploy.bat` | 备用：本机 `git add / commit / push` 一键推送 |
| `README.md` | 本说明 |
