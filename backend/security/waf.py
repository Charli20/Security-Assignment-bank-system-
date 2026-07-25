from fastapi import Request
from fastapi.responses import JSONResponse


# ==========================================
# Simple WAF Rules
# ==========================================

BLOCKED_PATTERNS = [
    "'",
    "--",
    ";",
    "DROP",
    "DELETE",
    "INSERT",
    "UPDATE",
    "SELECT",
    
    "JAVASCRIPT:"
]


async def waf_filter(request: Request):

    # Check full URL (path + query parameters)
    url = str(request.url).upper()

    for pattern in BLOCKED_PATTERNS:

        if pattern.upper() in url:

            return JSONResponse(
                status_code=403,
                content={
                    "message": "Blocked by Web Application Firewall (WAF)"
                }
            )

    return None