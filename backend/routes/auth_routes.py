"""登录相关接口。"""
from flask import Blueprint, jsonify, request
from werkzeug.security import check_password_hash

from auth import generate_token, token_required
from db import query_one

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    if not username or not password:
        return jsonify({"code": 400, "msg": "用户名和密码不能为空"})

    user = query_one(
        "SELECT id, username, password, role FROM users WHERE username = %s",
        (username,),
    )
    if not user or not check_password_hash(user["password"], password):
        return jsonify({"code": 400, "msg": "用户名或密码错误"})

    token = generate_token(user["id"], user["username"], user["role"])
    return jsonify({
        "code": 200,
        "msg": "登录成功",
        "data": {
            "token": token,
            "username": user["username"],
            "role": user["role"],
        },
    })


@auth_bp.get("/me")
@token_required
def me():
    """返回当前登录用户信息, 用于前端刷新页面后回填。"""
    from flask import g
    return jsonify({"code": 200, "data": g.current_user})
