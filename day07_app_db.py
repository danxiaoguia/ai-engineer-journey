# FastAPI 提供 Web 框架，Depends 是依赖注入，HTTPException 用来返回错误码
from fastapi import FastAPI, Depends, HTTPException
# BaseModel 用来定义请求体的结构（第 12 课用过）
from pydantic import BaseModel
# 标准库的 SQLite 接口
import sqlite3

# 创建应用实例，这个名字必须是 app，uvicorn 启动时要按这个名字找
app = FastAPI()

#python -m uvicorn day07_app_db:app --reload  去文件目录用过powershell运行命令启动服务，--reload表示代码修改后自动重启服务

# 数据库文件名，写成变量方便以后换路径
DB_FILE = "app.db"


# 建表函数：服务启动时调一次，保证表存在
def init_db():
    # 打开连接
    conn = sqlite3.connect(DB_FILE)
    # 拿游标
    cur = conn.cursor()
    # 建表，IF NOT EXISTS 保证重复执行不报错
    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)
    # 提交，让表真正建出来
    conn.commit()
    # 关连接
    conn.close()


# 模块被导入时立刻执行一次，所以服务一启动表就有了
init_db()


# 依赖函数：注意它用的是 yield，不是 return
def get_db():
    # yield 之前：请求进来时执行，准备好连接
    conn = sqlite3.connect(DB_FILE)
    try:
        # 把连接交给接口函数用；这里暂停，等请求处理完再继续往下走
        yield conn
    finally:
        # yield 之后：请求结束（无论成功还是抛异常）都会执行到这里
        conn.close()


# 请求体模型：客户端必须传这两个字段
class NoteIn(BaseModel):
    content: str
    created_at: str


# POST /notes：写入一条笔记
# conn 这个参数不是客户端传的，而是 Depends(get_db) 把连接"注入"进来的
@app.post("/notes")
def create_note(note: NoteIn, conn: sqlite3.Connection = Depends(get_db)):
    # 拿游标
    cur = conn.cursor()
    # 用 ? 占位符插入，值从 note 对象里取
    cur.execute(
        "INSERT INTO notes (content, created_at) VALUES (?, ?)",
        (note.content, note.created_at)
    )
    # 提交，真正落盘
    conn.commit()
    # 查刚插入那行的自增 id：last_insert_rowid() 是 SQLite 的内置函数
    cur.execute("SELECT last_insert_rowid()")
    # fetchone() 只取第一行，返回元组，[0] 取第一列
    new_id = cur.fetchone()[0]
    # 返回给客户端
    return {"id": new_id, "content": note.content}


# GET /notes：读出所有笔记
@app.get("/notes")
def list_notes(conn: sqlite3.Connection = Depends(get_db)):
    # 拿游标
    cur = conn.cursor()
    # 查询，ORDER BY id 保证按插入顺序返回（不加的话顺序不保证）
    cur.execute("SELECT id, content, created_at FROM notes ORDER BY id")
    # 取全部结果
    rows = cur.fetchall()
    # 列表推导式：把每个元组转成字典，方便 JSON 输出（第 11 课学过）
    return [{"id": r[0], "content": r[1], "created_at": r[2]} for r in rows]
