from pathlib import Path
from .stack_selector import StackSelector
from .scaffold import ScaffoldAgent
from .ci_cd import CICDAgent
from .deployer import DeployerAgent
from .clarifier import ClarifierAgent

class AgentFactory:
    def __init__(self, output_root: str = None):
        self.output_root = output_root or Path('.') / 'generated_projects'

    def create(self):
        stack_selector = StackSelector()
        scaffold = ScaffoldAgent(output_root=self.output_root)
        cicd = CICDAgent()
        deployer = DeployerAgent()
        clarifier = ClarifierAgent()
        return {
            'stack_selector': stack_selector,
            'scaffold': scaffold,
            'cicd': cicd,
            'deployer': deployer,
            'clarifier': clarifier,
        }