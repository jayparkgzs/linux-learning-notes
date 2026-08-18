from flask import Flask, request, redirect
import pymysql
import time

app = Flask(__name__)

def get_db_connection():
    for i in range(10):
        try:
            return pymysql.connect(
                host='localhost',
                user='root',
                password='123456',
                database='linux学习',
                charset='utf8mb4'
            )
        except Exception as e:
            print(f"等待数据库... {e}")
            time.sleep(2)
    raise Exception("无法连接数据库")

# 首页：展示所有笔记 + 新增表单
@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM 笔记 ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()

    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>我的学习笔记</title>
        <style>
            body { font-family: Arial; max-width: 800px; margin: 50px auto; padding: 20px; }
            h1 { color: #2c3e50; }
            .form-box { background: #f8f9fa; padding: 20px; border-radius: 8px; margin-bottom: 30px; }
            input, textarea { width: 100%; padding: 10px; margin: 8px 0; border: 1px solid #ddd; border-radius: 4px; box-sizing: border-box; }
            button { background: #3498db; color: white; padding: 10px 30px; border: none; border-radius: 4px; cursor: pointer; }
            button:hover { background: #2980b9; }
            .note { background: #fff; border-left: 4px solid #3498db; padding: 15px; margin: 15px 0; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
            .note h3 { margin: 0 0 5px 0; color: #2c3e50; }
            .note p { margin: 0; color: #555; }
            .note small { color: #999; }
            .delete-btn { color: #e74c3c; text-decoration: none; font-size: 14px; float: right; }
            .delete-btn:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <h1>🎉 我的学习笔记（全栈版）</h1>
        
        <div class="form-box">
            <h3>✏️ 新增笔记</h3>
            <form action="/add" method="POST">
                <input type="text" name="title" placeholder="标题（如：第四周）" required>
                <textarea name="content" rows="3" placeholder="内容（如：学习了 Docker 容器化部署）" required></textarea>
                <button type="submit">提交笔记</button>
            </form>
        </div>
        
        <h3>📋 笔记列表</h3>
    """
    
    for row in rows:
        html += f"""
        <div class="note">
            <a href="/delete/{row[0]}" class="delete-btn" onclick="return confirm('确定删除这条笔记？')">🗑️ 删除</a>
            <h3>{row[1]}</h3>
            <p>{row[2]}</p>
            <small>创建于：{row[3]}</small>
        </div>
        """
    
    html += "</body></html>"
    return html

# 新增笔记接口
@app.route('/add', methods=['POST'])
def add_note():
    title = request.form['title']
    content = request.form['content']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO 笔记 (标题, 内容) VALUES (%s, %s)", (title, content))
    conn.commit()
    conn.close()
    
    return redirect('/')

# 删除笔记接口
@app.route('/delete/<int:id>')
def delete_note(id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM 笔记 WHERE id = %s", (id,))
    conn.commit()
    conn.close()
    
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
