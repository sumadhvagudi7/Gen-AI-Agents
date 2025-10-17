import re

class PlannerAgent:
    def plan(self, prompt: str):
        tasks = []
        # detect auth requirement
        if re.search(r'auth|login|signup|register|users', prompt, re.I):
            tasks.append({'name': 'auth', 'intent': 'add authentication', 'clarify': 'Which auth method do you prefer? (jwt/session/third-party like google/github)'} )
        else:
            tasks.append({'name': 'auth', 'intent': 'no_auth', 'clarify': None})

        # detect real-time
        if re.search(r'real[- ]?time|socket|websocket', prompt, re.I):
            tasks.append({'name': 'real_time', 'intent': 'add real-time', 'clarify': 'Should real-time be via WebSocket or polling?'} )
        else:
            tasks.append({'name': 'real_time', 'intent': 'none', 'clarify': None})

        # detect data store preferences
        if re.search(r'analytics|reports|large|scale', prompt, re.I):
            tasks.append({'name': 'db', 'intent': 'postgres', 'clarify': None})
        elif re.search(r'chat|messages|document|json', prompt, re.I):
            tasks.append({'name': 'db', 'intent': 'mongodb', 'clarify': None})
        else:
            tasks.append({'name': 'db', 'intent': 'postgres', 'clarify': None})

        # frontend complexity
        if re.search(r'admin|dashboard|complex|graphs', prompt, re.I):
            tasks.append({'name': 'frontend', 'intent': 'react', 'clarify': None})
        else:
            tasks.append({'name': 'frontend', 'intent': 'react', 'clarify': None})

        return tasks