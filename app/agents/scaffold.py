from pathlib import Path
from jinja2 import Template
import shutil
import os

THIS_DIR = Path(__file__).parent
TEMPLATES_DIR = THIS_DIR / 'templates'

class ScaffoldAgent:
    def __init__(self, output_root: Path = None):
        self.output_root = Path(output_root or Path('.') / 'generated_projects')
        self.output_root.mkdir(parents=True, exist_ok=True)

    def create_project(self, project_name: str, stack, prompt: str, answers: dict) -> Path:
        project_path = self.output_root / project_name
        if project_path.exists():
            raise FileExistsError(f"Project path already exists: {project_path}")
        project_path.mkdir(parents=True)

        # render frontend
        if stack.frontend == 'react_vite':
            self._render_template_dir('frontend_react_vite', project_path / 'frontend', { 'project_name': project_name })

        # render backend
        if stack.backend == 'fastapi':
            self._render_template_dir('backend_fastapi', project_path / 'backend', { 'project_name': project_name, 'auth': stack.auth })

        # render db migration
        if stack.db == 'postgres':
            self._render_template_dir('db_postgres', project_path / 'db', {})

        return project_path

    def _render_template_dir(self, template_name: str, dest: Path, context: dict):
        src = TEMPLATES_DIR / template_name
        if not src.exists():
            raise FileNotFoundError(src)
        shutil.copytree(src, dest)

        # render jinja files
        for p in dest.rglob('*.j2'):
            tmpl = Template(p.read_text())
            out = tmpl.render(**context)
            target = p.with_suffix('')
            target.write_text(out)
            p.unlink()