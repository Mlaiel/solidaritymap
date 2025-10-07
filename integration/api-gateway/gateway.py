"""
Unified API Gateway for iacherie
Routes requests to 4 microservices
"""
from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import httpx
from typing import Optional
import os

app = FastAPI(
    title="iacherie API Gateway",
    version="1.0.0",
    description="Unified gateway for 4 modules: IA2GOOD, Guardian, EduVerify, MedCare"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Microservices endpoints
SERVICES = {
    "ia2good": os.getenv("IA2GOOD_URL", "http://ia2good-api:8001"),
    "guardian": os.getenv("GUARDIAN_URL", "http://guardian-api:8002"),
    "eduverify": os.getenv("EDUVERIFY_URL", "http://eduverify-api:8003"),
    "medcare": os.getenv("MEDCARE_URL", "http://medcare-api:8004"),
}


@app.get("/")
async def root():
    """Gateway root"""
    return {
        "app": "iacherie API Gateway",
        "version": "1.0.0",
        "status": "operational",
        "modules": {
            "ia2good": "/api/ia2good",
            "guardian": "/api/guardian",
            "eduverify": "/api/eduverify",
            "medcare": "/api/medcare"
        },
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check for all services"""
    health_status = {}
    
    async with httpx.AsyncClient(timeout=5.0) as client:
        for service_name, service_url in SERVICES.items():
            try:
                response = await client.get(f"{service_url}/health")
                health_status[service_name] = {
                    "status": "healthy" if response.status_code == 200 else "unhealthy",
                    "url": service_url
                }
            except Exception as e:
                health_status[service_name] = {
                    "status": "unavailable",
                    "error": str(e)
                }
    
    all_healthy = all(s["status"] == "healthy" for s in health_status.values())
    
    return {
        "gateway": "healthy",
        "services": health_status,
        "overall": "healthy" if all_healthy else "degraded"
    }


async def proxy_request(request: Request, service_name: str, path: str):
    """Proxy request to microservice"""
    if service_name not in SERVICES:
        raise HTTPException(status_code=404, detail=f"Service {service_name} not found")
    
    service_url = SERVICES[service_name]
    target_url = f"{service_url}{path}"
    
    # Prepare headers
    headers = dict(request.headers)
    headers.pop("host", None)  # Remove host header
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            # Forward request
            if request.method == "GET":
                response = await client.get(
                    target_url,
                    headers=headers,
                    params=request.query_params
                )
            elif request.method == "POST":
                body = await request.body()
                response = await client.post(
                    target_url,
                    headers=headers,
                    content=body
                )
            elif request.method == "PUT":
                body = await request.body()
                response = await client.put(
                    target_url,
                    headers=headers,
                    content=body
                )
            elif request.method == "DELETE":
                response = await client.delete(
                    target_url,
                    headers=headers
                )
            else:
                raise HTTPException(status_code=405, detail="Method not allowed")
            
            # Return response
            return JSONResponse(
                content=response.json() if response.content else {},
                status_code=response.status_code,
                headers=dict(response.headers)
            )
        
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="Gateway timeout")
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail=f"Service {service_name} unavailable")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Gateway error: {str(e)}")


# Route handlers for each module
@app.api_route("/api/ia2good/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def ia2good_proxy(request: Request, path: str):
    """Proxy to IA2GOOD service"""
    return await proxy_request(request, "ia2good", f"/api/ia2good/{path}")


@app.api_route("/api/guardian/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def guardian_proxy(request: Request, path: str):
    """Proxy to Guardian service"""
    return await proxy_request(request, "guardian", f"/api/guardian/{path}")


@app.api_route("/api/eduverify/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def eduverify_proxy(request: Request, path: str):
    """Proxy to EduVerify service"""
    return await proxy_request(request, "eduverify", f"/api/eduverify/{path}")


@app.api_route("/api/medcare/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def medcare_proxy(request: Request, path: str):
    """Proxy to MedCare service"""
    return await proxy_request(request, "medcare", f"/api/medcare/{path}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "gateway:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
