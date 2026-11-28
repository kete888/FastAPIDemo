#  用于写fastapi  的后端路由
#  1.导包
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path  # 专门用于写路径的库

# 2. 构建fastapi对象
app = FastAPI()

# print(__file__)
# 挂载静态文件目录（用于加载 CSS/JS/图片等资源）
# 找打static目录的绝对路径
STATIC_DIR = Path(__file__).parent / "static"
#把static目录下的内容挂载给app
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# 3.构建一个路由函数：返回前端的html页面
@app.get("/")
async def index():
    """首页：返回前端页面"""
    # 相对路径  多个页面来回跳转，容易出现index.html找不到的情况
    # return FileResponse( "index.html", media_type="text/html")
    # 绝对路径
    return FileResponse(STATIC_DIR/"index.html", media_type="text/html")


if __name__ == "__main__":
    # 把 fastapi启动起来
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8001, reload=True)





