from fastapi import FastAPI
from starlette.responses import HTMLResponse

app = FastAPI()

@app.get("/")
async def simple_landing():
    return HTMLResponse("""
    <html>
    <head><title>Page de test simple</title></head>
    <body>
        <h1>Page de test</h1>
        <p>Ceci est une page web statique simple pour test.</p>
    </body>
    </html>
    """)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000)
