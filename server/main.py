
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import subprocess

app = FastAPI()

app.mount("/", StaticFiles(directory="client", html=True), name="static")

class CodeRequest(BaseModel):
    code: str

@app.post("/evaluate")
async def evaluate_code(code_req: CodeRequest):
    try:
        with open("temp.py", "w") as f:
            f.write(code_req.code)
        result = subprocess.run(["python", "temp.py"], capture_output=True, text=True, timeout=5)
        return {"output": result.stdout + result.stderr}
    except Exception as e:
        return {"output": str(e)}
