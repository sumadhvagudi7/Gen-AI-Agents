from pathlib import Path
import json

class ClarifierAgent:
    def __init__(self, storage: Path = Path('.clarifier')):
        self.storage = Path(storage)
        self.storage.mkdir(exist_ok=True)

    def ask(self, question: str) -> str:
        # Synchronously ask via CLI input
        print('\nCLARIFICATION NEEDED:\n', question)
        ans = input('Your answer: ').strip()
        # store
        idx = len(list(self.storage.glob('ans_*.json')))+1
        (self.storage / f'ans_{idx}.json').write_text(json.dumps({'q': question, 'a': ans}))
        return ans