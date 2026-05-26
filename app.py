from fastapi import FastAPI
from agent import Agent16
app = FastAPI(title="Personalized-News-Forecaster")
agent = Agent16()

@app.post("/execute")
async def execute(payload: dict):
    return agent.execute(payload)
