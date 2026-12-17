from fastapi import FastAPI
from exceptions import (
    PincodeNotFoundError,
    pincode_not_found_handler,
    InvalidPincodeError,
    invalid_pincode_handler
)
from models import (
    LocationResponse, 
    BulkRequest, 
    PincodeRequest, 
    BulkResponse
)
from data import pincode_db

app = FastAPI(
    title="Pincode Lookup API",
    description="Auto fill city and state from Indian pincode at the time of checkout",
    version="1.0.0"
)

# Register custom exception handler
app.add_exception_handler(PincodeNotFoundError, pincode_not_found_handler)
app.add_exception_handler(InvalidPincodeError, invalid_pincode_handler)

@app.get("/health")
def root():
    """A health check API"""
    return {
        "success": True, "message": "Pincode Lookup API is running!"
    }

@app.get("/pincode/{code}", response_model=LocationResponse)
def lookup_pincode(code: str):
    if len(code) != 6 or not code.isdigit():
        raise InvalidPincodeError(code, "Must be exactly 6 digit")

    if code not in pincode_db:
        raise PincodeNotFoundError(code)

    return pincode_db[code]

@app.post("/pincode/bulk", response_model=BulkResponse)
def bulk_lookup(request: BulkRequest):
    results = []
    missing = []

    for code in request.pincodes:
        if code in pincode_db:
            results.append(pincode_db[code])
        else:
            missing.append(code)

    return BulkResponse(
        found=len(results),
        not_found=len(missing),
        results=results,
        missing=missing
    )