"""应用配置: 数据库连接、JWT 密钥等。生产环境请改用环境变量。"""


class Config:
    # MySQL
    MYSQL_HOST = "localhost"
    MYSQL_PORT = 3306
    MYSQL_USER = "root"
    MYSQL_PASSWORD = "123456"
    MYSQL_DB = "student_management"
    MYSQL_CHARSET = "utf8mb4"

    # JWT
    SECRET_KEY = "change-me-in-production-please"
    JWT_ALGORITHM = "HS256"
    JWT_EXPIRE_HOURS = 2
