# docker-images/python-base/Dockerfile
FROM python:3.9-slim

COPY requirements.txt .
#RUN pip install --no-cache-dir -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com

# 配置阿里云镜像源为默认
RUN pip config set global.index-url https://mirrors.aliyun.com/pypi/simple/ \
    && pip config set global.trusted-host mirrors.aliyun.com

# 先升级pip到最新稳定版（明确指定版本号更可靠）
RUN pip install --no-cache-dir --upgrade pip==25.1.1

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 创建非 root 用户
RUN useradd --create-home --shell /bin/bash ojuser
USER ojuser
WORKDIR /home/ojuser

# 复制运行脚本（可选）
COPY --chown=ojuser:ojuser run.sh /usr/local/bin/run.sh
RUN chmod +x /usr/local/bin/run.sh

# 默认命令：等待挂载代码执行
CMD ["bash"]