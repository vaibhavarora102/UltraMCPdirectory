import subprocess
import requests

def get_container_name(service_name: str):
    mapping = {
        "service-a": "service-a",
        "service-b": "service-b"
    }
    return mapping.get(service_name)


def get_service_logs(service_name: str, lines: int = 20) -> str:
    container = get_container_name(service_name)

    if not container:
        return "Invalid service name"

    cmd = f"docker exec {container} tail -n {lines} {service_name}.log"
    result = subprocess.check_output(cmd, shell=True)
    return result.decode()



def check_health(service_name: str) -> str:
    """
    Calls the /health endpoint of the service
    """
    port_map = {
        "service-a": 8001,
        "service-b": 8002
    }

    port = port_map.get(service_name)

    if not port:
        return "Invalid service name"

    try:
        response = requests.get(f"http://localhost:{port}/health", timeout=2)
        return response.text
    except Exception as e:
        return f"Health check failed: {str(e)}"


def restart_service(service_name: str) -> str:
    """
    Restart a Docker container
    """
    container = get_container_name(service_name)

    if not container:
        return "Invalid service name"

    try:
        cmd = f"docker restart {container}"
        result = subprocess.check_output(cmd, shell=True)
        return result.decode()
    except Exception as e:
        return f"Error restarting service: {str(e)}"