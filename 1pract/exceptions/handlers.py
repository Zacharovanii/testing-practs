from fastapi import FastAPI, Request, HTTPException, Response
from fastapi.exceptions import RequestValidationError

from .base import AppException
from api_response import APIResponse


async def http_exception_handler(request: Request, exc: HTTPException):
    return APIResponse.fail(
        message=str(exc.detail),
        request=request,
        status_code=exc.status_code,
    )


async def app_exception_handler(request: Request, exc: AppException):
    return APIResponse.fail(
        message=exc.message,
        code=exc.code,
        request=request,
        status_code=exc.status_code,
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError,
) -> Response:
    return APIResponse.fail(
        message=f"{exc.errors()[0]["loc"]}: {exc.errors()[0]["msg"]}",
        code="VALIDATION_ERROR",
        request=request,
        status_code=422,
    )


def init_handlers(app: FastAPI):
    app.add_exception_handler(HTTPException, http_exception_handler)
    app.add_exception_handler(AppException, app_exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
