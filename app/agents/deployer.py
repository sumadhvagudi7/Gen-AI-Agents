from pathlib import Path
import textwrap

class DeployerAgent:
    def create_deployment_artifacts(self, project_path: Path, stack):
        # docker-compose
        dc = textwrap.dedent(f"""
        version: '3.8'
        services:
          backend:
            build: ./backend
            ports:
              - "8000:8000"
            env_file: .env
          db:
            image: postgres:15
            environment:
              - POSTGRES_PASSWORD=ChangeMe123!
            ports:
              - "5432:5432"
        """)
        (project_path / 'docker-compose.yml').write_text(dc)

        # backend Dockerfile
        backend_df = textwrap.dedent("""
        FROM python:3.11-slim
        WORKDIR /app
        COPY backend/pyproject.toml ./
        RUN pip install --no-cache-dir -r backend/requirements.txt
        COPY backend/ ./backend
        CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
        """)
        (project_path / 'Dockerfile').write_text(backend_df)