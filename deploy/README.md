# we-mp-rss · 部署文件

服务器上 root 用户的部署模板。

## 安装步骤

```bash
# 1. 拉最新代码 (假设已经 git clone 到 /root/we-mp-rss)
cd /root/we-mp-rss
git pull

# 2. 改密码 (重要!)
nano deploy/we-mp-rss.service
# 把 PASSWORD=CHANGE-ME-NOW 改成你自己的强密码

# 3. 装 systemd 服务
sudo cp deploy/we-mp-rss.service /etc/systemd/system/

# 4. 启用 + 启动
sudo systemctl daemon-reload
sudo systemctl enable we-mp-rss
sudo systemctl start we-mp-rss

# 5. 查状态
sudo systemctl status we-mp-rss --no-pager
sudo journalctl -u we-mp-rss -n 30 --no-pager
```

## 更新流程

```bash
cd /root/we-mp-rss
git pull
source .venv/bin/activate
pip install -r requirements.txt   # 如有新依赖
sudo systemctl restart we-mp-rss
```

## 路径约定

| 项 | 路径 |
|---|---|
| 代码 | `/root/we-mp-rss/` |
| Python venv | `/root/we-mp-rss/.venv/` |
| 后端 | `127.0.0.1:8001`(内部,nginx 反代) |
| 数据 | `/root/we-mp-rss/data/`(SQLite + wx.lic,**记得备份**) |
| 配置 | `/root/we-mp-rss/config.yaml`(不在 git 里) |
| 日志 | `/root/we-mp-rss/server.log` + `journalctl -u we-mp-rss` |

## 管理后台访问

we-mp-rss 自己的 admin UI 不通过 8080 暴露(8080 是工坊的 React)。如需直接管理:

- 阿里云安全组开 8001,直接访问 `http://IP:8001/`
- 或加一个 nginx server block 在 8081 端口反代(推荐)

详见项目根目录 `DEPLOY.md`。
