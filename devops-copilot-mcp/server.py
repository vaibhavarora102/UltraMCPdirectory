from fastmcp import FastMCP
from core import get_service_logs, check_health, restart_service

mcp = FastMCP("devops-mcp")

@mcp.tool()
def get_service_logs(
    service_name: str,
    lines: int = 20
) -> str:
    """
    Retrieve the most recent logs from a given service.

    Use this tool when you need to debug issues, investigate failures,
    or understand recent behavior of a service.

    Parameters:
    - service_name: Name of the service (e.g., "service-a", "service-b")
    - lines: Number of recent log lines to fetch (default: 20)

    Returns:
    - A string containing recent log entries, including errors, warnings,
      and request traces.

    Notes:
    - Look for keywords like ERROR, WARNING, or slow response times.
    - Useful for diagnosing failing health checks or performance issues.
    """
    return get_service_logs(service_name, lines)


@mcp.tool()
def check_service_health(service_name: str) -> str:
    """
    Check the health status of a service.

    Use this tool to determine whether a service is functioning correctly.
    It calls the /health endpoint of the service.

    Parameters:
    - service_name: "service-a" or "service-b"

    Returns:
    - Health status response from the service.

    Guidance:
    - If health is failing repeatedly, investigate logs using get_service_logs.
    - If errors persist, consider restarting the service.
    """
    from core import check_health
    return check_health(service_name)


@mcp.tool()
def restart_service_tool(service_name: str) -> str:
    """
    Restart a service container.

    Use this tool when a service is unhealthy or stuck.

    Parameters:
    - service_name: "service-a" or "service-b"

    Returns:
    - Result of the restart command.

    Guidance:
    - Only restart after confirming issues via logs or failed health checks.
    - After restarting, verify using check_service_health.
    """
    from core import restart_service
    return restart_service(service_name)


if __name__ == "__main__":
    mcp.run()