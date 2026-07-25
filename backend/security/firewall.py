from fastapi import Request
from fastapi.responses import JSONResponse


# ==========================================
# Simulated Blocked IP List
# ==========================================

BLOCKED_IPS = [
    "192.168.1.100",
    "10.0.0.50"
]


async def firewall_filter(request: Request):

    client_ip = request.client.host

    if client_ip in BLOCKED_IPS:

        return JSONResponse(
            status_code=403,
            content={
                "message": "Blocked by Firewall"
            }
        )

    return None