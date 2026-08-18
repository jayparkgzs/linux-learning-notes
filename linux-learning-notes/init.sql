CREATE DATABASE IF NOT EXISTS linux学习 CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE linux学习;

CREATE TABLE IF NOT EXISTS 笔记 (
    id INT AUTO_INCREMENT PRIMARY KEY,
    标题 VARCHAR(100),
    内容 TEXT,
    创建时间 TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO 笔记 (标题, 内容) VALUES ('第一周', '成功部署了 Nginx 网站');
INSERT INTO 笔记 (标题, 内容) VALUES ('第二周', '开始学习 MySQL 数据库');
INSERT INTO 笔记 (标题, 内容) VALUES ('第三周', '用 Flask 连接数据库并展示动态内容');
INSERT INTO 笔记 (标题, 内容) VALUES ('第四周', '用 Docker 容器化部署应用');
