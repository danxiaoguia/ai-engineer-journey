# 从 fastapi 包里导入 FastAPI 这个类，它就是你整个应用的“容器”
from fastapi import FastAPI

# 创建一个 FastAPI 实例
app = FastAPI()

# 这是一个装饰器：它把紧跟着的函数“注册”到 app 上，并记下方法和路径
# app.get 表示只接受 GET 请求；"/" 表示根路径，也就是 http://127.0.0.1:8000/ 本身
@app.get("/")
def hello():
    # 返回一个字典；FastAPI 会自动把它序列化成 JSON 响应体
    return {"message": "hello, AI engineer!"}



# ========== 接口 2：路径参数 ==========
# 路径里的 {name} 是占位符：访问 /hello/xixi 时，name 自动拿到 "xixi"
@app.get("/hello/{name}")
def hello_name(name: str):        # name: str 这个类型注解，FastAPI 用它做校验、也用它生成文档
    return {"message": f"hello, {name}"}   # f-string 把变量插进字符串


# ========== 接口 3：查询参数 ==========
# 参数名没出现在路径里 → FastAPI 自动把它当成查询参数，也就是 URL 里 ?a=1&b=2 那部分
@app.get("/add")
def add(a: int, b: int):          # 声明成 int：传 "3" 会转成 3；传 "abc" 直接拒绝并返回 422
    return {"result": a + b}      # 加号对两个 int 就是数学加法


# BaseModel 是 pydantic 的基类，用来声明“数据结构”；它就是你以前写的 struct 定义
from pydantic import BaseModel


# 定义请求体长什么样：继承 BaseModel，把字段写成类属性 + 类型注解
class AskRequest(BaseModel):
    question: str              # 必填字段：不传就报 422
    max_words: int = 100       # 有默认值 = 选填字段：不传就自动用 100


# 函数参数类型标成 AskRequest，FastAPI 就知道“去请求体里找 JSON，并按这个模型校验”
@app.post("/ask")
def ask(req: AskRequest):
    # 这里先用字符串拼接假装调用模型；W8 会替换成真的 HTTP 请求
    answer = f"（占位回答）你问的是：{req.question}"
    # 返回字典，自动转 JSON
    return {"answer": answer, "max_words": req.max_words}
