from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import models, schemas, database
from .judge.tasks import judge_submission
from .database import engine
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import json

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple Online Judge")

# 挂载静态文件目录
app.mount("/static", StaticFiles(directory="static"), name="static")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/submit/", response_model=schemas.SubmissionResponse)
def submit_code(sub: schemas.SubmissionCreate, db: Session = Depends(get_db)):
    db_sub = models.Submission(code=sub.code, language=sub.language)
    db.add(db_sub)
    db.commit()
    db.refresh(db_sub)

    # 异步判题
    judge_submission.delay(db_sub.id)

    return db_sub

@app.get("/result/{submission_id}", response_model=schemas.SubmissionResponse)
def get_result(submission_id: int, db: Session = Depends(get_db)):
    sub = db.query(models.Submission).filter(models.Submission.id == submission_id).first()
    return sub

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Simple Online Judge</title>
    <link rel="stylesheet" href="/static/style.css">
</head>
<body>
    <h1>🧪 Simple Online Judge</h1>
    <textarea id="code" placeholder="请输入 Python 代码，例如：print('Hello OJ!')">print("Hello from OJ!")</textarea><br>
    <button onclick="submitCode()">运行</button>

    <div id="result" class="result" style="display:none;"></div>

    <script>
        let submissionId = null;
        let pollInterval = null;

        async function submitCode() {
            const code = document.getElementById("code").value;
            const btn = document.querySelector("button");
            btn.disabled = true;
            document.getElementById("result").style.display = "none";

            try {
                const res = await fetch("/submit/", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({code: code, language: "python"})
                });
                const data = await res.json();
                if (data.id) {
                    submissionId = data.id;
                    showResult("pending", "提交成功，正在判题...");
                    startPolling();
                } else {
                    throw new Error("提交失败");
                }
            } catch (e) {
                showResult("error", "❌ 提交出错: " + e.message);
                btn.disabled = false;
            }
        }

        function startPolling() {
            pollInterval = setInterval(async () => {
                try {
                    const res = await fetch(`/result/${submissionId}`);
                    const data = await res.json();
                    if (data.status !== "pending" && data.status !== "running") {
                        clearInterval(pollInterval);
                        document.querySelector("button").disabled = false;
                    }
                    showResult(data.status, formatOutput(data));
                } catch (e) {
                    console.error(e);
                }
            }, 1000);
        }

        function formatOutput(data) {
            let msg = `[状态] ${data.status}\\n`;
            if (data.output) {
                msg += `[输出]\\n${data.output}`;
            }
            return msg;
        }

        function showResult(status, text) {
            const el = document.getElementById("result");
            el.textContent = text;
            el.style.display = "block";
            // 设置状态样式
            el.className = "result status-" + 
                (status === "accepted" ? "accepted" : 
                 ["pending", "running"].includes(status) ? status : "error");
        }
    </script>
</body>
</html>
"""