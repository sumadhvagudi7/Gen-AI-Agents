from pathlib import Path
import shutil

THIS_DIR = Path(__file__).parent
TEMPLATES_DIR = THIS_DIR / 'templates' / 'github_actions'

class CICDAgent:
    def create_workflows(self, project_path: Path, stack):
        workflows_dir = project_path / '.github' / 'workflows'
        workflows_dir.mkdir(parents=True, exist_ok=True)
        # copy templates
        for src in TEMPLATES_DIR.glob('*.yml'):
            shutil.copy(src, workflows_dir / src.name)