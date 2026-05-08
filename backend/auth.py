"""JWT 鉴权工具: 签发/解析 token, 提供 token_required / role_required 装饰器。"""
from datetime import datetime, timedelta, timezone
from functools import wraps

import jwt
from flask import g, jsonify, request

from config import Config


def generate_token(user_id: int, username: str, role: str) -> str:
    """根据用户信息签发 JWT, 默认有效期来自 Config.JWT_EXPIRE_HOURS。"""
    payload = {
        "user_id": user_id,
        "username": username,
        "role": role,
        "exp": datetime.now(tz=timezone.utc) + timedelta(hours=Config.JWT_EXPIRE_HOURS),
        "iat": datetime.now(tz=timezone.utc),
    }
    return jwt.encode(payload, Config.SECRET_KEY, algorithm=Config.JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    return jwt.decode(token, Config.SECRET_KEY, algorithms=[Config.JWT_ALGORITHM])


def _extract_token() -> str | None:
    auth = request.headers.get("Authorization", "")
    if auth.startswith("Bearer "):
        return auth[7:].strip()
    return None


def token_required(f):
    """要求请求携带有效 JWT, 解析结果挂在 g.current_user 上。"""

    @wraps(f)
    def decorated(*args, **kwargs):
        token = _extract_token()
        if not token:
            return jsonify({"code": 401, "msg": "未登录或缺少 token"}), 401
        try:
            payload = decode_token(token)
        except jwt.ExpiredSignatureError:
            return jsonify({"code": 401, "msg": "token 已过期, 请重新登录"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"code": 401, "msg": "token 无效"}), 401

        g.current_user = payload
        return f(*args, **kwargs)

    return decorated


def role_required(*allowed_roles: str):
    """要求当前用户角色属于 allowed_roles 之一, 必须在 token_required 之后使用。"""

    def wrapper(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            user = getattr(g, "current_user", None)
            if user is None:
                return jsonify({"code": 401, "msg": "未登录"}), 401
            if user.get("role") not in allowed_roles:
                return jsonify({"code": 403, "msg": "权限不足"}), 403
            return f(*args, **kwargs)

        return decorated

    return wrapper
