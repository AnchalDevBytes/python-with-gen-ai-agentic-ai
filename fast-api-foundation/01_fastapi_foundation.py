from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="FastAPI Foundation",
    description=(
        "This is a foundational FastAPI application that serves as a starting point for building robust and scalable web applications."
        " It includes essential features such as routing, request handling, and response formatting."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

@app.get("/")
def read_root():
    """Root endpoint - Health check"""
    # FastAPI convert this dict into JSON
    return { "message": "Welcome to the Swiggy application!", "status": "healthy" }

@app.get("/about")
def about():
    """Returns API Metadata"""
    return {
        "service": "order-service",
        "team": "backend platform",
        "region": "ap-south-1",
        "version": "1.0.2"
    }

@app.get("/orders")
def list_order():
    """Get Recent Orders"""
    return {
        "orders": [
            {"id": 1, "items": "Butter Chicken", "status": "delivered"},
            {"id": 2, "items": "Kadhai Chicken", "status": "delivered"},
            {"id": 3, "items": "Paneer", "status": "delivered"}
        ]
    }

@app.get("/orders/status")
def order_status():
    """Get Order Status"""
    return {
        "total_today": 2_340_23,
        "top_city": "Bengaluru"
    }

@app.get("/debug/request-info")
async def request_info(request: Request):
    """Inspect the raw request object"""
    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params),
    }

@app.get(
    "/orders/active",
    summary="Get active orders",
    description=(
        "Returns all orders that are currently being prepared"
        "or are out of delivery"
    ),
    tags=["orders"],
    response_description="List of active orders response",
    deprecated=False,
)
def get_active_order():
    """This docstring also appears in  docs"""
    return {
        "active_orders": [
            {"id": 1, "item": "Masala Dosa", "status": "out_for_delivery" }
        ]
    }

@app.get("/restaurants", tags=["restaurants"])
def list_restro():
    """Another docstring for another endpoints"""
    return {
        "restaurants": [
            {"test": "test"}
        ]
    }