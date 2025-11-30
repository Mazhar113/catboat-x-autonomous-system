from fastapi import FastAPI, WebSocket, HTTPException
from pydantic import BaseModel
import asyncio

app = FastAPI(title='Catboat-X FastAPI Backend')

# In-memory telemetry store (demo)
telemetry = {'odom': None, 'obstacles': []}

class Goal(BaseModel):
    x: float
    y: float
    z: float = 0.0

@app.get('/telemetry/live')
def get_live():
    return telemetry

@app.post('/navigation/autodock')
async def autodock(goal: Goal):
    # Placeholder simplified autodock routine - returns planned path (mock)
    path = [{'x': goal.x * t/10.0, 'y': goal.y * t/10.0} for t in range(11)]
    return {'status':'ok','path': path}

@app.post('/ai/detect_collision')
def detect_collision(obstacles: dict):
    # simplistic check: if any obstacle within 5m of origin -> collision risk
    for o in obstacles.get('obstacles', []):
        if (o.get('x',0)**2 + o.get('y',0)**2)**0.5 < 5.0:
            return {'collision': True}
    return {'collision': False}

@app.post('/power/solar')
def solar_report(power_kw: float):
    # store or compute simple metric
    return {'status':'accepted', 'reported_kw': power_kw}

@app.get('/system/health')
def system_health():
    return {'battery_pct': 78, 'autonomy_mode':'assisted', 'last_event':'All nominal'}

# WebSocket for live telemetry (clients can subscribe)
@app.websocket('/ws/telemetry')
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            # send telemetry snapshot every second
            await websocket.send_json(telemetry)
            await asyncio.sleep(1.0)
    except Exception:
        await websocket.close()
