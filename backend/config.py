# ==========================================
# JWT Configuration
# ==========================================

SECRET_KEY = "securebankingsecretkey"

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 30



# ==========================================
# Application
# ==========================================

APP_NAME = "Secure Banking System"

VERSION = "1.0"

# AES Configuration
AES_SECRET_KEY = "OEj9MbXWZsDqP7phos99X6JJstY4lVISsbPRRX3MY20="


# from fastapi import FastAPI

# # Routers
# from backend.authentication.routes import router as auth_router
# from backend.accounts.route import router as account_router
# from backend.cards.routes import router as card_router
# from backend.transaction.routes import router as transaction_router
# from backend.customer.routes import router as customer_router
# from backend.admin.routes import router as admin_router


# # API Gateway middleware
# from backend.api_gateway.middleware import security_middleware


# app = FastAPI(
#     title="Secure Banking System",
#     version="1.0",
#     description="Secure Banking System Prototype"
# )


# # ==========================================
# # Security Middleware
# # ==========================================

# app.middleware("http")(security_middleware)



# # ==========================================
# # Register Routers
# # ==========================================

# app.include_router(auth_router)

# app.include_router(account_router)

# app.include_router(card_router)

# app.include_router(transaction_router)

# app.include_router(customer_router)

# app.include_router(admin_router)



# # ==========================================
# # Health Check
# # ==========================================

# @app.get("/health")
# def health():

#     return {
#         "status": "Backend Working"
#     }