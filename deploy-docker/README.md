# irweb — 跳板服务器部署

## 概述

本目录包含反向代理服务器的 Docker 部署配置，用于将龙芯 VM（无公网 IP）上的 Web 应用暴露到公网。

## 工作原理

龙芯 VM 通过 SSH 反向隧道将本地端口映射到本机 localhost，Nginx 负责将公网 HTTP 请求转发到隧道端口。

```
公网请求 → :80 (Nginx) → 127.0.0.1:18888 → SSH 隧道 → 龙芯 :80 (前端)
公网请求 → :80 (Nginx) → 127.0.0.1:18001 → SSH 隧道 → 龙芯 :8001 (后端)
```

## 文件结构

```
deploy-docker/
├── docker-compose.yml    # Nginx 容器，network_mode: host
├── nginx.conf            # 反向代理规则
└── README.md             # 本文件
```

## 部署

### 前置条件

- 安装了 Docker 和 docker compose
- 80 端口未被占用

### 步骤

**1. 创建隧道专用用户**

```bash
sudo useradd -m -s /usr/sbin/nologin irweb
sudo mkdir -p /home/irweb/.ssh
sudo chmod 700 /home/irweb/.ssh
```

**2. 添加龙芯 VM 公钥**

```bash
echo 'ssh-ed25519 AAAAC3NzaC11ZDI1NTE5AAAAIG6odVTk2kX3GCzbZLJd0u985pWMe0IrGWaTncIVTHnv vmuser@wine00k10118' | sudo tee /home/irweb/.ssh/authorized_keys
sudo chmod 600 /home/irweb/.ssh/authorized_keys
sudo chown -R irweb:irweb /home/irweb/.ssh
```

**3. 启动 Nginx**

```bash
cd deploy-docker
docker compose up -d
```

**4. 放行 80 端口**

根据服务器环境执行对应命令，并在云服务商安全组中放行 TCP 80。

```bash
sudo ufw allow 80/tcp                              # Ubuntu
sudo firewall-cmd --add-port=80/tcp --permanent     # CentOS/RHEL
```

**5. 验证**

隧道建立后（由龙芯侧配置），访问 `http://<服务器IP>` 应返回工业巡检仪表盘页面。

## 传递信息

部署完成后，将以下信息交给隧道配置方（龙芯侧）：

```
服务器 IP
SSH 端口（默认 22）
SSH 用户名：irweb
```
