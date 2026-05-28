from fastapi import FastAPI

app = FastAPI(title="market-data-service", version="1.0.0")

@app.get("/actuator/health")
def health(): return {"status": "UP"}

@app.get("/actuator/health/live")
def liveness(): return {"status": "UP"}

@app.get("/actuator/health/ready")
def readiness(): return {"status": "UP"}

@app.get('/quotes/{symbol}')
def route_0(): return {'status': 'ok', 'path': '/quotes/{symbol}'}

@app.get('/quotes/{symbol}/history')
def route_1(): return {'status': 'ok', 'path': '/quotes/{symbol}/history'}

@app.get('/symbols')
def route_2(): return {'status': 'ok', 'path': '/symbols'}

@app.post('/subscriptions')
def route_3(): return {'status': 'ok', 'path': '/subscriptions'}


