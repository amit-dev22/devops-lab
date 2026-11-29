FROM python:3.12-slim
ARG APP_VERSION=1.0
ENV APP_VERSION=$APP_VERSION PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
COPY wheels/ /wheels/
RUN pip install --no-cache-dir --no-index --find-links=/wheels -r requirements.txt
COPY src/ .
RUN useradd -u 1000 -m appuser
USER 1000
EXPOSE 5000
CMD ["gunicorn","--bind","0.0.0.0:5000","--workers","1","--threads","2","--access-logfile","-","app:app"]
