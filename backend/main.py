from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import arrivals, flights, trends, seasonality

app = FastAPI(
    title       = "AtlasIQ API",
    description = "Morocco Tourism Intelligence Platform",
    version     = "1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins     = ["*"],
    allow_credentials = True,
    allow_methods     = ["*"],
    allow_headers     = ["*"],
)

app.include_router(arrivals.router)
app.include_router(flights.router)
app.include_router(trends.router)
app.include_router(seasonality.router)


@app.get("/")
def root():
    return {"status": "ok", "platform": "AtlasIQ"}


@app.get("/health")
def health():
    return {"status": "healthy"}