from fastapi import FastAPI
from core import get_service_logs, check_health, restart_service

app = FastAPI()

@app.post("/get-logs")
def get_service_logs(service_name: str, lines: int = 20):
    try:
        logs = get_service_logs(service_name, lines)
        return {"logs": logs}
    except Exception as e:
        return {"error": str(e)}

@app.get("/check-health")
def check_health_api(service_name: str):
    return {"result": check_health(service_name)}


@app.post("/restart-service")
def restart_service_api(service_name: str):
    return {"result": restart_service(service_name)}