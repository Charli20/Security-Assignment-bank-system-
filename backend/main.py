from backend.authentication.routes import router as auth_router
from backend.accounts.route import router as account_router
from backend.cards.routes import router as card_router
from backend.transaction.routes import router as transaction_router
from backend.customer.routes import router as customer_router
from backend.admin.routes import router as admin_router

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api_gateway.routes import router as api_gateway_router
from backend.api_gateway.middleware import security_middleware
from backend.bootstrap_admin import ensure_admin_user

app = FastAPI(
    title="Secure Banking System",
    version="1.0",
    description="Secure Banking System Prototype"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(security_middleware)

app.include_router(auth_router)
app.include_router(account_router)
app.include_router(card_router)
app.include_router(transaction_router)
app.include_router(customer_router)
app.include_router(admin_router)
app.include_router(api_gateway_router)


@app.on_event("startup")
def startup_event():
    ensure_admin_user()


@app.get("/health")
def health():
    return {
        "status": "Backend Working"
    }