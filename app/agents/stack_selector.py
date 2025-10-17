from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class Stack:
    frontend: str
    backend: str
    db: str
    auth: str
    deploy: str

class StackSelector:
    def select_stack(self, prompt: str, preferences: Dict[str, Any], answers: Dict[str, Any]) -> Stack:
        # default
        frontend = preferences.get('frontend') or 'react_vite'
        backend = preferences.get('backend') or 'fastapi'
        db = preferences.get('db') or 'postgres'
        auth = answers.get('auth') or preferences.get('auth') or 'jwt'
        deploy = preferences.get('deploy') or 'docker-compose'

        return Stack(frontend=frontend, backend=backend, db=db, auth=auth, deploy=deploy)
