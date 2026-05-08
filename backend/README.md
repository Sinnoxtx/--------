# Backend - Flask

学生信息管理系统的后端，基于 Flask + PyMySQL + JWT。

## 启动

```bash
pip install -r requirements.txt
python app.py
```

默认监听 `0.0.0.0:5000`，开启 debug。

## 配置

编辑 [config.py](config.py)：

- `MYSQL_HOST` / `MYSQL_PORT` / `MYSQL_USER` / `MYSQL_PASSWORD` / `MYSQL_DB`
- `SECRET_KEY` —— JWT 签名密钥（生产必须改成长随机串）
- `JWT_EXPIRE_HOURS` —— token 有效期（默认 2 小时）

## 模块说明

| 文件 | 职责 |
| --- | --- |
| `app.py` | 创建 Flask 应用，注册蓝图、CORS、错误处理 |
| `db.py` | PyMySQL 连接封装，挂在 Flask `g` 上，请求结束自动关闭 |
| `auth.py` | JWT 签发/解析、`@token_required`、`@role_required` 装饰器 |
| `routes/auth_routes.py` | `/api/login`、`/api/me` |
| `routes/class_routes.py` | `/api/class` CRUD |
| `routes/student_routes.py` | `/api/student` CRUD（含学生角色只看自己） |

## 鉴权流程

1. 客户端 `POST /api/login` 提交 `username` + `password`
2. 后端用 `check_password_hash` 比对（密码以 `pbkdf2:sha256` 哈希存储）
3. 通过则签发 JWT（含 `user_id` / `username` / `role` / `exp`）
4. 客户端后续请求需在 Header 带 `Authorization: Bearer <token>`
5. `@token_required` 解析 token，并把 payload 挂到 `flask.g.current_user`
6. `@role_required('admin')` 进一步限制角色
