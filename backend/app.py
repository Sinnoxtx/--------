"""Flask 应用入口: 装载配置、CORS、蓝图、错误处理。"""
from flask import Flask, jsonify
from flask_cors import CORS

from config import Config
from db import close_db
from routes.auth_routes import auth_bp
from routes.class_routes import class_bp
from routes.student_routes import student_bp


def create_app() -> Flask:
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/api/*": {"origins": "*"}})

    app.teardown_appcontext(close_db)

    app.register_blueprint(auth_bp, url_prefix="/api")
    app.register_blueprint(class_bp, url_prefix="/api/class")
    app.register_blueprint(student_bp, url_prefix="/api/student")

    @app.errorhandler(404)
    def _not_found(_):
        return jsonify({"code": 404, "msg": "接口不存在"}), 404

    @app.errorhandler(500)
    def _server_error(_):
        return jsonify({"code": 500, "msg": "服务器内部错误"}), 500

    @app.get("/api/ping")
    def ping():
        return jsonify({"code": 200, "msg": "pong"})

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
