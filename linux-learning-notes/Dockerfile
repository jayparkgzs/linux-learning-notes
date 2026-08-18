FROM python:3.12-slim
WORKDIR /app
COPY app.py .
RUN pip install flask pymysql -i https://pypi.tuna.tsinghua.edu.cn/simple
EXPOSE 5000
CMD ["python", "app.py"]
