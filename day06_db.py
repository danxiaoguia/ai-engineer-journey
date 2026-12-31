# sqlite3 是 Python 标准库，不用 pip install，直接导入
import sqlite3

# 连接数据库文件：app.db 不存在就自动创建一个空库；存在就直接打开
# 这一步只是"打开连接"，还没有做任何数据操作
conn = sqlite3.connect("app.db")

# 创建游标：所有 SQL 都通过它来执行，它相当于 C 里操作文件的那个"句柄"
cur = conn.cursor()

# 建表：IF NOT EXISTS 表示"表不存在才创建"，反复运行这段代码不会报错
# 三列：id 自增主键、content 文本（不允许为空）、created_at 时间字符串
cur.execute("""
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL
)
""")

# 插入一条数据；? 是占位符，真正的值在第二个参数（元组）里按顺序填进去
# 千万不要用 f-string 把值拼进 SQL —— 那是 SQL 注入的入口
cur.execute(
    "INSERT INTO notes (content, created_at) VALUES (?, ?)",
    ("第一条笔记", "2026-12-31")
)

# commit 才是真正"落盘"：不 commit，数据只存在于内存中的事务里，进程一退就没了
conn.commit()

# 查询：SELECT 后面写要哪些列，FROM 表名
cur.execute("SELECT id, content, created_at FROM notes")

# fetchall() 把结果一次全取回来，返回一个列表，每个元素是一行（元组）
for row in cur.fetchall():
    print(row)

# 关闭连接，释放文件句柄（跟 C 的 fclose 同理，但 Python 有 GC，不关也不会立即泄漏）
conn.close()
