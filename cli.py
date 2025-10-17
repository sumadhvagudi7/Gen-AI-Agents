from app.orchestrator import Orchestrator
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--name', default='my_generated_app')
parser.add_argument('--prompt', default='A todo app for teams with auth and reporting')
args = parser.parse_args()

orc = Orchestrator()
project_path = orc.build_project(args.name, args.prompt)
print('Generated project at:', project_path)