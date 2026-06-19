# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

"设备检修知识检索与作业系统 (Smart Maintenance Copilot)" — 工业巡检 AI 辅助仪表盘。前端 Next.js 静态导出 + 后端 Python 纯标准库 + 可切换 DeepSeek/本地 llama.cpp 推理。

## 构建与部署

### 前端

```powershell
cd D:\irweb\webapp
# 本地开发：后端在 localhost:8001
set NEXT_PUBLIC_API_BASE=http://localhost:8001 && npx next dev
# 生产构建：前后端同域，API_BASE 留空
set NEXT_PUBLIC_API_BASE= && npx next build  # 产物在 out/
# 上传到龙芯 VM
cd out && tar czf /tmp/frontend.tar.gz . && scp /tmp/frontend.tar.gz loongson:/tmp/
# VM 上解压：cd /home/www/irweb && rm -rf * && tar xzf /tmp/frontend.tar.gz
```

### 后端

后端是单文件 Python stdlib 程序，零 pip 依赖。上传后 systemd 管理：
- 代码位置：`/opt/irbackend/main_stdlib.py`
- 图片索引：`/opt/irbackend/image_index.json`
- 图片目录：`/opt/irbackend/images/`（58 张 PDF 提取图）
- systemd 服务：`irbackend.service`（开机自启，监听 :8001）

### LLM 后端切换

```bash
# 切到 DeepSeek API
sudo sed -i 's|http://127.0.0.1:8080|https://api.deepseek.com|' /opt/irbackend/main_stdlib.py && sudo systemctl restart irbackend
# 切到本地 llama.cpp
sudo sed -i 's|https://api.deepseek.com|http://127.0.0.1:8080|' /opt/irbackend/main_stdlib.py && sudo systemctl restart irbackend
```

### llama.cpp

- 编译产物：`/tmp/llama.cpp/build/bin/llama-server`
- 模型：`/home/vmuser/models/qwen2-{0_5b,1_5b}-instruct-q4_k_m.gguf`
- systemd 服务：`llama-server.service`（:8080，OpenAI 兼容 API）

## 架构

### 前端 (`webapp/`)

Next.js 16 App Router 单页应用，`output: 'export'` 静态导出。唯一的页面是 `app/page.tsx` (`InspectionDashboard`)，状态全在顶层用 `useState` 管理，无路由、无状态管理库。

六块面板：TopBar → VideoMonitor（左）→ SOPWorkflow（中）→ 文档搜索 + AIAssistant（右）→ TaskStatusBar（底）。

API 通信：`const API_BASE = process.env.NEXT_PUBLIC_API_BASE || ""`。生产部署时前后端同域，Nginx 代理 `/api/*` 和 `/ws/*` 到后端 :8001。WebSocket 用于检测数据推送和告警。

AI 助手支持 `[云端] [本地]` 切换：POST `/api/chat` 时带 `"model": "cloud"|"local"`，后端据此路由到 DeepSeek 或 llama.cpp。本地模式跳过图片混排（模型太弱不支持）。

### 后端 (`irbackend/main_stdlib.py`)

纯 Python 3.6+ 标准库 HTTP 服务（`http.server.HTTPServer` + `ThreadingMixIn`）。核心功能：
- `POST /api/chat` — RAG 对话：关键词检索 6 个预提取文档块 → 拼 prompt → 调 DeepSeek/llama → `intersperse_images()` 图文混排
- `GET/PUT /api/tasks` — SOP 步骤 CRUD
- `WS /ws/detections`、`/ws/alerts` — 实时数据推送（需后端支持 WebSocket 升级）
- `GET /api/images/{filename}` — 静态图片服务

配置通过 os.environ 读取，默认值在文件顶部 L20-23。

### 部署拓扑

```
用户浏览器
    │
    ▼
Nginx :80 (/home/www/irweb — 静态前端)
    ├── /api/* → proxy_pass → Backend :8001
    └── /ws/*  → proxy_pass → Backend :8001

Backend (:8001) — irbackend.service
    ├── POST /api/chat → DeepSeek API 或 llama-server :8080
    └── 文档检索：6 块预提取章节 + n-gram 匹配

llama-server (:8080) — 可选本地推理
```

### 龙芯 VM 访问链路

龙芯 VM 无公网 IP，通过反向 SSH 隧道暴露：

```
龙芯 :80 → ssh -R 18888:localhost:80 → 5090(47.92.39.162):18888
                                              ↓
                              Windows ssh -L 8888:localhost:18888 5090
                                              ↓
                              浏览器 http://127.0.0.1:8888
```

- 隧道已 systemd 化：`irweb-tunnel.service`，开机自启，断线自动重连
- 跳板机：5090 GPU (47.92.39.162:6668, yanghuiwei)
- Windows SSH config 别名 `loongson`（ProxyJump 经 5090）和 `5090`

## 关键约束

- **龙芯 Python 3.11.6**，但生产后端兼容 3.6+ stdlib（阿里云旧环境遗留）
- **GitHub 从龙芯不可达**，用 gitee/hf-mirror/modelscope 替代
- **5090 无 sudo**，端口 >1024 可用，已确认 8080/9000/9090 等可监听
- **云防火墙封 TCP 入站**（除 SSH 6668），公网暴露需走 SSH 隧道或反向代理
- **龙芯 3A5000 纯 CPU 推理**：0.5B ~8 t/s、1.5B ~2 t/s，精度不足以替代 DeepSeek RAG，仅做国产算力演示
- **网页终端 heredoc 自动缩进**：写 Shell/Python 文件用 `printf` 或从 Windows 写好 scp 上传
