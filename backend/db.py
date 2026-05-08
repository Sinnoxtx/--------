"""MySQL 连接封装: 使用 PyMySQL + Flask 应用上下文管理连接。"""
import pymysql
from flask import g

from config import Config


def get_db():
    """获取当前请求的数据库连接, 不存在则创建并挂在 g 上。"""
    if "db" not in g:
        g.db = pymysql.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DB,
            charset=Config.MYSQL_CHARSET,
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=False,
        )
    return g.db


def close_db(e=None):
    """请求结束时关闭连接。"""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query_one(sql, args=None):
    cur = get_db().cursor()
    try:
        cur.execute(sql, args or ())
        return cur.fetchone()
    finally:
        cur.close()


def query_all(sql, args=None):
    cur = get_db().cursor()
    try:
        cur.execute(sql, args or ())
        return cur.fetchall()
    finally:
        cur.close()


def execute(sql, args=None):
    """执行写操作并提交, 返回受影响行数与 lastrowid。"""
    conn = get_db()
    cur = conn.cursor()
    try:
        affected = cur.execute(sql, args or ())
        conn.commit()
        return affected, cur.lastrowid
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()
