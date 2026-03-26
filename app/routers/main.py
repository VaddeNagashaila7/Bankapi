# app/routers/main.py

from fastapi import FastAPI
from app.routers.router_registry import RouterRegistry


def register_routes(app: FastAPI):
    """
    Attach all routers to the FastAPI app using the registry.
    """

    for route in RouterRegistry.get_all_routes():
        app.include_router(
            route["router"],
            prefix=route["prefix"],
            tags=route["tags"]
        )