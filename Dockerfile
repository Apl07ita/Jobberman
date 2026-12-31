FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app 

COPY pyproject.toml uv.lock ./ 
RUN uv sync --frozen --no-install-project 

COPY . .
RUN uv sync --frozen

CMD ["sh", "-c", "uv run alembic upgrade head && uv run fastapi run --host 0.0.0.0 --port 8200"]
