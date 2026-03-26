# app/core/exceptions.py

from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from pydantic import ValidationError

async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail},
    )

async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "status": "error",
            "message": "Validation error",
            "details": exc.errors(),
        },
    )
# from fastapi import Request, HTTPException
# from fastapi.responses import JSONResponse
# from starlette.exceptions import HTTPException as StarletteHTTPException
# from pydantic import ValidationError


# async def http_exception_handler(request: Request, exc: StarletteHTTPException):
#     return JSONResponse(
#         status_code=exc.status_code,
#         content={"status": "error", "message": exc.detail},
#     )


# async def validation_exception_handler(request: Request, exc: ValidationError):
#     return JSONResponse(
#         status_code=422,
#         content={
#             "status": "error",
#             "message": "Validation error",
#             "details": exc.errors(),
#         },
#     )
# # # app/core/exceptions.py

# # from fastapi import Request, HTTPException
# # from fastapi.responses import JSONResponse
# # from starlette import status


# # async def http_exception_handler(request: Request, exc: HTTPException):
# #     return JSONResponse(
# #         status_code=exc.status_code,
# #         content={
# #             "status": "error",
# #             "message": exc.detail,
# #         },
# #     )


# # async def validation_exception_handler(request: Request, exc):
# #     return JSONResponse(
# #         status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
# #         content={
# #             "status": "error",
# #             "message": "Validation Error",
# #             "details": exc.errors(),
# #         },
# #     )