import subprocess
import tempfile
import os
from pathlib import Path

def run_code_in_docker(code: str, language: str = "python") -> dict:
    if language != "python":
        return {"status": "error", "output": "Only Python supported in demo"}

    # 创建临时代码文件
    with tempfile.TemporaryDirectory() as tmpdir:
        code_path = Path(tmpdir) / "solution.py"
        code_path.write_text(code)

        # 构建 Docker 命令
        cmd = [
            "docker", "run", "--rm",
            "--network=none",               # 禁用网络
            "--memory=64m",                 # 内存限制
            "--cpus=0.5",                   # CPU 限制
            "--pids-limit=16",              # 进程数限制
            "--read-only",                  # 文件系统只读
            f"--volume={tmpdir}:/work:ro",  # 挂载代码（只读）
            "--user=1000",                  # 非 root 用户
            "oj-python-base",               # 预构建的镜像
            "timeout", "2", "python3", "/work/solution.py"
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=3)
            output = result.stdout or result.stderr
            if result.returncode == 124:  # timeout 命令超时返回 124
                return {"status": "time_limit_exceeded", "output": "Time Limit Exceeded"}
            elif result.returncode != 0:
                return {"status": "runtime_error", "output": output[:500]}
            else:
                return {"status": "accepted", "output": output[:500]}
        except subprocess.TimeoutExpired:
            return {"status": "time_limit_exceeded", "output": "Judge Timeout"}
        except Exception as e:
            return {"status": "system_error", "output": str(e)}
