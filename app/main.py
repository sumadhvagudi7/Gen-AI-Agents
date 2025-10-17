from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.orchestrator import Orchestrator
import uvicorn

app = FastAPI(title="Multi-Agent Site Builder")

class BuildRequest(BaseModel):
    project_name: str
    prompt: str
    preferences: dict = {}

# create orchestrator (uses default factory)
orc = Orchestrator()

@app.post('/build')
async def build(req: BuildRequest):
    try:
        result = orc.build_project(req.project_name, req.prompt, req.preferences)
        return {"status": "ok", "project_path": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)