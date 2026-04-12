FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY ./shared /app/shared

COPY ./services/data_service/pyproject.toml ./services/data_service/uv.lock* ./services/data_service/

WORKDIR /app/services/data_service

RUN uv sync --frozen --no-cache --no-install-project

COPY ./services/data_service .

CMD ["uv", "run", "python", "main.py"]