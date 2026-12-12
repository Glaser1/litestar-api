FROM python:3.14.2-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH="/"

WORKDIR /src/

COPY . .

COPY docker-entrypoint.sh /src/docker-entrypoint.sh
RUN chmod +x /src/docker-entrypoint.sh

ENTRYPOINT ["/src/docker-entrypoint.sh" ]

RUN pip install -r requirements.txt --no-cache-dir

CMD ["litestar", "--app", "app:app", "run", "--host", "0.0.0.0", "--port", "8000", "--workers", "4", "--granian-access-log"]
