FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN mkdir -p /data && chown nobody /data
USER nobody
EXPOSE 8000
CMD ["python","app.py","--storage-dir","/data"]
