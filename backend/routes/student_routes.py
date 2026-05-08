"""学生管理接口: admin 拥有全量权限, student 只能查询自己。"""
from flask import Blueprint, g, jsonify, request

from auth import role_required, token_required
from db import execute, query_all, query_one

student_bp = Blueprint("student", __name__)

_BASE_SELECT = (
    "SELECT s.id, s.student_name AS studentName, s.gender, s.age, "
    "s.class_id AS classId, c.class_name AS className, s.phone, "
    "s.user_id AS userId, s.created_at AS createdAt "
    "FROM students s LEFT JOIN classes c ON s.class_id = c.id "
)


@student_bp.get("")
@token_required
def list_students():
    user = g.current_user
    if user["role"] == "admin":
        rows = query_all(_BASE_SELECT + "ORDER BY s.id ASC")
    else:
        rows = query_all(
            _BASE_SELECT + "WHERE s.user_id = %s ORDER BY s.id ASC",
            (user["user_id"],),
        )
    return jsonify({"code": 200, "data": rows})


def _validate_payload(data: dict) -> tuple[str | None, dict | None]:
    """简单校验, 返回 (错误信息, 整理后的字段)。错误为 None 表示通过。"""
    name = (data.get("studentName") or "").strip()
    gender = (data.get("gender") or "").strip()
    age = data.get("age")
    class_id = data.get("classId")
    phone = (data.get("phone") or "").strip()

    if not name:
        return "学生姓名不能为空", None
    if gender not in ("男", "女"):
        return "性别只能是 男 或 女", None
    try:
        age = int(age)
        if age <= 0 or age > 150:
            raise ValueError
    except (TypeError, ValueError):
        return "年龄必须是合法的正整数", None
    if class_id is not None and class_id != "":
        try:
            class_id = int(class_id)
        except (TypeError, ValueError):
            return "班级 id 不合法", None
        if not query_one("SELECT id FROM classes WHERE id = %s", (class_id,)):
            return "选择的班级不存在", None
    else:
        class_id = None

    return None, {
        "studentName": name,
        "gender": gender,
        "age": age,
        "classId": class_id,
        "phone": phone,
    }


@student_bp.post("")
@token_required
@role_required("admin")
def create_student():
    data = request.get_json(silent=True) or {}
    err, fields = _validate_payload(data)
    if err:
        return jsonify({"code": 400, "msg": err})

    _, new_id = execute(
        "INSERT INTO students (student_name, gender, age, class_id, phone) "
        "VALUES (%s, %s, %s, %s, %s)",
        (fields["studentName"], fields["gender"], fields["age"],
         fields["classId"], fields["phone"]),
    )
    return jsonify({"code": 200, "msg": "添加成功", "data": {"id": new_id}})


@student_bp.put("/<int:sid>")
@token_required
@role_required("admin")
def update_student(sid: int):
    if not query_one("SELECT id FROM students WHERE id = %s", (sid,)):
        return jsonify({"code": 404, "msg": "学生不存在"})

    data = request.get_json(silent=True) or {}
    err, fields = _validate_payload(data)
    if err:
        return jsonify({"code": 400, "msg": err})

    execute(
        "UPDATE students SET student_name = %s, gender = %s, age = %s, "
        "class_id = %s, phone = %s WHERE id = %s",
        (fields["studentName"], fields["gender"], fields["age"],
         fields["classId"], fields["phone"], sid),
    )
    return jsonify({"code": 200, "msg": "修改成功"})


@student_bp.delete("/<int:sid>")
@token_required
@role_required("admin")
def delete_student(sid: int):
    if not query_one("SELECT id FROM students WHERE id = %s", (sid,)):
        return jsonify({"code": 404, "msg": "学生不存在"})

    execute("DELETE FROM students WHERE id = %s", (sid,))
    return jsonify({"code": 200, "msg": "删除成功"})
