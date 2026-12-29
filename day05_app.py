# 从 fastapi 包里导入 FastAPI 这个类，它就是你整个应用的“容器”
from fastapi import FastAPI, HTTPException, Request # 导入 HTTPException 异常类

from fastapi.responses import JSONResponse # 导入 JSONResponse 响应类

# Depends 用来声明依赖；Header 用来从请求头里取字段
from fastapi import Depends, Header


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



# ========== 接口 5：业务规则不满足时主动报错 ==========
@app.get("/square/{n}")
def square(n: int):                       # 路径参数 n，声明成 int 会自动转换并校验格式
    if n < 0:                             # 业务规则：负数不能求平方（假设的业务）
        # HTTPException 是“主动抛出 HTTP 错误”的异常类
        # status_code 决定返回给客户端的状态码；detail 会原样出现在响应 JSON 的 detail 字段里
        raise HTTPException(status_code=400, detail="n 不能是负数")
    return {"result": n * n}              # 正常路径：返回平方值



# ========== 全局兜底：任何未捕获的异常都走这里 ==========
# 装饰器接收一个异常类；传 Exception 表示“捕获所有异常”
@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):  # async def 定义异步函数，FastAPI 原生支持
    # 把真实原因打到服务端控制台，只有你能看到；真实项目里这里会写进日志文件
    print(f"[未捕获异常] {type(exc).__name__}: {exc}")   # type(exc).__name__ 取异常类名，如 ZeroDivisionError
    # 返回给客户端的只有一句通用话术，不带堆栈、不带路径、不带框架信息
    return JSONResponse(status_code=500, content={"detail": "服务器内部错误"})


# ========== 故意制造崩溃的接口，用来验证兜底是否生效 ==========
@app.get("/boom")
def boom():
    return 1 / 0        # 除零，Python 必定抛 ZeroDivisionError



# ========== 依赖函数：可以被多个接口复用 ==========
# 参数 x_token 声明成 Header，FastAPI 就会去请求头里找 X-Token 这个字段（下划线自动转连字符）
# default="" 表示没传这个头时当成空字符串，而不是直接报 422
def verify_token(x_token: str = Header(default="")):
    if x_token != "secret123":                      # 真实项目里这里会比对一个长期密钥或解析 JWT
        # 401 = 未认证；403 = 已认证但没权限，两者别混用
        raise HTTPException(status_code=401, detail="token 无效")
    return True                                     # 返回值会被注入到接口函数的参数里


# ========== 受保护的接口 ==========
@app.get("/protected")
def protected(ok: bool = Depends(verify_token)):     # Depends 告诉 FastAPI：先跑 verify_token
    # 如果 verify_token 抛了 401，这里的代码根本不会执行
    return {"message": "你通过了校验"}
