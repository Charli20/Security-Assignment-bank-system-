from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from backend.security.firewall import firewall_filter
from backend.security.waf import waf_filter
from backend.security.ids import detect_intrusion
from backend.security.logger import log_request, log_security


class SecurityMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        url = str(request.url)

        firewall_response = await firewall_filter(request)
        if firewall_response is not None:
            log_security(f"Firewall blocked {client_ip} -> {url}")
            return firewall_response

        waf_response = await waf_filter(request)
        if waf_response is not None:
            log_security(f"WAF blocked {client_ip} -> {url}")
            return waf_response

        if detect_intrusion(client_ip):
            log_security(f"IDS alert for {client_ip}")
            return JSONResponse(status_code=429, content={"message": "Suspicious activity detected"})

        response = await call_next(request)
        log_request(request.method, url, client_ip, response.status_code)
        return response


async def security_middleware(request: Request, call_next):
    client_ip = request.client.host if request.client else "unknown"
    url = str(request.url)

    firewall_response = await firewall_filter(request)
    if firewall_response is not None:
        log_security(f"Firewall blocked {client_ip} -> {url}")
        return firewall_response

    waf_response = await waf_filter(request)
    if waf_response is not None:
        log_security(f"WAF blocked {client_ip} -> {url}")
        return waf_response

    if detect_intrusion(client_ip):
        log_security(f"IDS alert for {client_ip}")
        return JSONResponse(status_code=429, content={"message": "Suspicious activity detected"})

    response = await call_next(request)
    log_request(request.method, url, client_ip, response.status_code)
    return response