-- ============================================================
-- 学生信息管理系统 - 数据库初始化脚本
-- 数据库: student_management
-- 字符集: utf8mb4 (支持中文与 emoji)
-- ============================================================
--
-- 默认账号 (密码均为 123456):
--   admin / 123456     (管理员)
--   stu001 ~ stu005    (普通学生)
--
-- 密码哈希说明:
--   下方所有用户的 password 字段使用 werkzeug 的
--   pbkdf2:sha256 算法生成, 明文均为 123456
--   如需重新生成, 在 Python 中执行:
--     from werkzeug.security import generate_password_hash
--     print(generate_password_hash('123456', method='pbkdf2:sha256'))
-- ============================================================

DROP DATABASE IF EXISTS student_management;
CREATE DATABASE student_management DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE student_management;

-- ----------------------------
-- 1. users 用户表
-- ----------------------------
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE COMMENT '登录账号',
    password VARCHAR(255) NOT NULL COMMENT '密码哈希 (werkzeug pbkdf2:sha256)',
    role VARCHAR(20) NOT NULL DEFAULT 'student' COMMENT '角色: admin / student',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

-- ----------------------------
-- 2. classes 班级表
-- ----------------------------
CREATE TABLE classes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    class_name VARCHAR(50) NOT NULL UNIQUE COMMENT '班级名称',
    teacher VARCHAR(50) NOT NULL COMMENT '班主任',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='班级表';

-- ----------------------------
-- 3. students 学生信息表
-- ----------------------------
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL COMMENT '学生姓名',
    gender VARCHAR(10) NOT NULL COMMENT '性别',
    age INT NOT NULL COMMENT '年龄',
    class_id INT COMMENT '所属班级 id',
    phone VARCHAR(20) COMMENT '联系电话',
    user_id INT NULL COMMENT '关联的登录账号 (允许为空, 管理员录入的不一定有账号)',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_student_class FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE SET NULL,
    CONSTRAINT fk_student_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='学生信息表';

-- ============================================================
-- 模拟测试数据
-- ============================================================

-- 用户数据 (密码统一为 123456)
INSERT INTO users (username, password, role) VALUES
('admin',  'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'admin'),
('stu001', 'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'student'),
('stu002', 'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'student'),
('stu003', 'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'student'),
('stu004', 'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'student'),
('stu005', 'pbkdf2:sha256:1000000$Qme63S3dAFg0zrq2$b9b1b5a6cc4766b9c20b9723d7fd8dc02cfc4f2f76fa47609e1e867b4f6d16d0', 'student');

-- 班级数据
INSERT INTO classes (class_name, teacher) VALUES
('计科2101', '张伟'),
('软件2102', '李娜'),
('网络2103', '王强'),
('数据2104', '赵敏');

-- 学生数据 (前 5 条绑定 stu001~stu005 账号, 其余为管理员录入未绑定账号)
INSERT INTO students (student_name, gender, age, class_id, phone, user_id) VALUES
('陈一帆', '男', 20, 1, '13800000001', 2),
('林晓彤', '女', 19, 1, '13800000002', 3),
('黄子轩', '男', 21, 2, '13800000003', 4),
('周诗雅', '女', 20, 3, '13800000004', 5),
('吴俊杰', '男', 22, 4, '13800000005', 6),
('刘思源', '男', 20, 1, '13800000006', NULL),
('孙佳琪', '女', 19, 2, '13800000007', NULL),
('郑浩然', '男', 21, 2, '13800000008', NULL),
('钱若曦', '女', 20, 3, '13800000009', NULL),
('马天宇', '男', 22, 3, '13800000010', NULL),
('朱梓涵', '女', 19, 4, '13800000011', NULL),
('胡安然', '男', 20, 4, '13800000012', NULL),
('高雨欣', '女', 21, 1, '13800000013', NULL),
('唐子墨', '男', 20, 2, '13800000014', NULL),
('许嘉怡', '女', 19, 3, '13800000015', NULL);

-- ============================================================
-- 验证语句 (可选执行查看)
-- ============================================================
-- SELECT * FROM users;
-- SELECT * FROM classes;
-- SELECT s.id, s.student_name, s.gender, s.age, c.class_name, s.phone, u.username
-- FROM students s
-- LEFT JOIN classes c ON s.class_id = c.id
-- LEFT JOIN users u ON s.user_id = u.id;
