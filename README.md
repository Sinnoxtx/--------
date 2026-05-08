# 学生信息管理系统

一个简单的前后端分离学生信息管理系统。后端使用 Flask + JWT + MySQL，前端使用 Vue 3 + Element Plus + Pinia + Vue Router。

## 功能清单

- 用户登录（JWT 鉴权，密码 pbkdf2:sha256 哈希存储）
- 角色权限：管理员 / 学生
- 班级管理：增删改查（仅管理员可写）
- 学生管理：增删改查（管理员全量；学生角色只能查看自己）
- 前端：登录页、首页统计卡、班级管理、学生管理（含搜索、班级筛选）

## 目录结构

```
question/
├── README.md              本文件
├── sql/
│   └── init.sql           数据库初始化脚本（建库 + 建表 + 测试数据）
├── backend/               Flask 后端
│   ├── app.py             入口
│   ├── config.py          数据库 / JWT 配置
│   ├── db.py              MySQL 连接封装
│   ├── auth.py            JWT 工具 + 装饰器
│   ├── routes/            蓝图（auth / class / student）
│   ├── requirements.txt
│   └── README.md
└── frontend/              Vue 3 前端
    ├── package.json
    ├── vite.config.js
    ├── index.html
    └── src/
        ├── main.js
        ├── App.vue
        ├── router/        路由 + 守卫
        ├── api/           axios 封装与各模块接口
        ├── stores/        Pinia 状态
        ├── layout/        Layout
        └── views/         Login / Dashboard / ClassManage / StudentManage
```

## 技术栈

| 层 | 技术 |
| --- | --- |
| 前端 | Vue 3、Vite、Vue Router 4、Pinia 2、Element Plus、axios |
| 后端 | Flask 3、Flask-CORS、PyMySQL、PyJWT、Werkzeug |
| 数据库 | MySQL 5.7+ / MySQL 8.x |

## 启动步骤

### 1. 准备数据库

确保本机已安装 MySQL，使用 root 账号（或修改 `backend/config.py` 改用其他账号）执行：

```bash
mysql -uroot -p < sql/init.sql
```

脚本会自动创建 `student_management` 数据库及三张表，并插入测试数据。

### 2. 启动后端

```bash
cd backend
pip install -r requirements.txt
python app.py
```

默认监听 `http://localhost:5000`。

如果你的 MySQL 密码不是 `123456`，请修改 [backend/config.py](backend/config.py) 中的 `MYSQL_PASSWORD`。

### 3. 启动前端

```bash
cd frontend
npm install
npm run dev
```

默认监听 `http://localhost:5173`，会自动打开浏览器。已在 [frontend/vite.config.js](frontend/vite.config.js) 配置 `/api` 代理到后端。

## 默认账号

所有账号密码均为 `123456`。

| 账号 | 角色 | 权限 |
| --- | --- | --- |
| `admin` | 管理员 | 全部增删改查 |
| `stu001` ~ `stu005` | 学生 | 仅可查看自己的学籍信息 |

## 接口一览

| 方法 | 路径 | 说明 | 权限 |
| --- | --- | --- | --- |
| POST | `/api/login` | 登录，返回 JWT | 公开 |
| GET | `/api/me` | 当前用户信息 | 已登录 |
| GET | `/api/class` | 班级列表 | 已登录 |
| POST | `/api/class` | 新增班级 | admin |
| PUT | `/api/class/<id>` | 修改班级 | admin |
| DELETE | `/api/class/<id>` | 删除班级 | admin |
| GET | `/api/student` | 学生列表（学生角色只看自己） | 已登录 |
| POST | `/api/student` | 新增学生 | admin |
| PUT | `/api/student/<id>` | 修改学生 | admin |
| DELETE | `/api/student/<id>` | 删除学生 | admin |

请求头需带 `Authorization: Bearer <token>`（除 `/api/login` 外）。

## 常见问题

**1. 后端启动报 `Access denied for user 'root'@'localhost'`？**
修改 [backend/config.py](backend/config.py) 中的 `MYSQL_PASSWORD` 为正确密码。

**2. 前端登录提示用户名或密码错误？**
确认已成功执行 `sql/init.sql`，并使用上方默认账号。

**3. 想换密码？**
在 Python 中执行：
```python
from werkzeug.security import generate_password_hash
print(generate_password_hash('新密码', method='pbkdf2:sha256'))
```
将输出值更新到 `users.password` 即可。

**4. CORS 报错？**
后端已开启 `flask-cors`，若仍异常请确认前端通过 Vite 代理（`/api`）请求，或检查浏览器控制台。
