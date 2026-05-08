"""班级管理接口: GET 登录可访问, 写操作仅 admin。"""
from flask import Blueprint, jsonify, request

from auth import role_required, token_required
from db import execute, query_all, query_one

class_bp = Blueprint("class", __name__)


@class_bp.get("")
@token_required
def list_classes():
    rows = query_all(
        "SELECT id, class_name AS className, teacher, created_at AS createdAt "
        "FROM classes ORDER BY id ASC"
    )
    return jsonify({"code": 200, "data": rows})


@class_bp.post("")
@token_required
@role_required("admin")
def create_class():
    data = request.get_json(silent=True) or {}
    class_name = (data.get("className") or "").strip()
    teacher = (data.get("teacher") or "").strip()
    if not class_name or not teacher:
        return jsonify({"code": 400, "msg": "班级名称和班主任不能为空"})

    if query_one("SELECT id FROM classes WHERE class_name = %s", (class_name,)):
        return jsonify({"code": 400, "msg": "班级名称已存在"})

    _, new_id = execute(
        "INSERT INTO classes (class_name, teacher) VALUES (%s, %s)",
        (class_name, teacher),
    )
    return jsonify({"code": 200, "msg": "添加成功", "data": {"id": new_id}})


@class_bp.put("/<int:cid>")
@token_required
@role_required("admin")
def update_class(cid: int):
    data = request.get_json(silent=True) or {}
    class_name = (data.get("className") or "").strip()
    teacher = (data.get("teacher") or "").strip()
    if not class_name or not teacher:
        return jsonify({"code": 400, "msg": "班级名称和班主任不能为空"})

    if not query_one("SELECT id FROM classes WHERE id = %s", (cid,)):
        return jsonify({"code": 404, "msg": "班级不存在"})

    dup = query_one(
        "SELECT id FROM classes WHERE class_name = %s AND id <> %s",
        (class_name, cid),
    )
    if dup:
        return jsonify({"code": 400, "msg": "班级名称已存在"})

    execute(
        "UPDATE classes SET class_name = %s, teacher = %s WHERE id = %s",
        (class_name, teacher, cid),
    )
    return jsonify({"code": 200, "msg": "修改成功"})


@class_bp.delete("/<int:cid>")
@token_required
@role_required("admin")
def delete_class(cid: int):
    if not query_one("SELECT id FROM classes WHERE id = %s", (cid,)):
        return jsonify({"code": 404, "msg": "班级不存在"})

    execute("DELETE FROM classes WHERE id = %s", (cid,))
    return jsonify({"code": 200, "msg": "删除成功"})
