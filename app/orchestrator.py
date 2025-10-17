from .agents.factory import AgentFactory
from .agents.planner import PlannerAgent
from .agents.scaffold import ScaffoldAgent
from .agents.ci_cd import CICDAgent
from .agents.deployer import DeployerAgent
from .agents.clarifier import ClarifierAgent
import logging

logger = logging.getLogger(__name__)

class Orchestrator:
    def __init__(self, config: dict = None):
        factory = AgentFactory()
        components = factory.create()
        self.stack_selector = components['stack_selector']
        self.scaffold = components['scaffold']
        self.cicd = components['cicd']
        self.deployer = components['deployer']
        self.clarifier = components['clarifier']
        self.planner = PlannerAgent()

    def build_project(self, project_name: str, prompt: str, preferences: dict = None) -> str:
        # 1. Planner decomposes prompt into requirements
        tasks = self.planner.plan(prompt)
        logger.info('Planner produced tasks: %s', tasks)

        # 2. If unclear, clarifier asks user questions (synchronous call in this scaffold)
        unresolved = [t for t in tasks if t.get('clarify')]
        answers = {}
        for r in unresolved:
            q = r['clarify']
            ans = self.clarifier.ask(q)
            answers[r['name']] = ans

        # 3. Decide stack
        stack = self.stack_selector.select_stack(prompt, preferences or {}, answers)
        logger.info('Selected stack: %s', stack)

        # 4. Scaffold files
        project_path = self.scaffold.create_project(project_name, stack, prompt, answers)

        # 5. Generate CI/CD
        self.cicd.create_workflows(project_path, stack)

        # 6. Create Dockerfiles / compose / k8s manifests
        self.deployer.create_deployment_artifacts(project_path, stack)

        return str(project_path)