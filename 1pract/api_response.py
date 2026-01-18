from datetime import datetime, UTC

from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import status, Request


class APIResponse(JSONResponse):
    def __init__(
        self,
        *,
        success: bool,
        data=None,
        error=None,
        status_code: int = status.HTTP_200_OK,
        headers=None,
        request: Request | None = None,
    ):
        super().__init__(
            content=jsonable_encoder(
                {
                    "success": success,
                    "data": data,
                    "error": error,
                    "meta": (
                        {"path": request.url.path, "timestamp": datetime.now(UTC)}
                        if request
                        else {}
                    ),
                }
            ),
            status_code=status_code,
            headers=headers,
        )

    @classmethod
    def ok(
        cls,
        data=None,
        *,
        request: Request | None = None,
        status_code: int = status.HTTP_200_OK,
    ) -> "APIResponse":
        return cls(
            success=True,
            data=data,
            error=None,
            status_code=status_code,
            request=request,
        )

    @classmethod
    def fail(
        cls,
        *,
        message: str,
        code: str | None = None,
        status_code: int = status.HTTP_400_BAD_REQUEST,
        request: Request | None = None,
    ) -> "APIResponse":
        return cls(
            success=False,
            data=None,
            error={
                "message": message,
                "code": code,
            },
            request=request,
            status_code=status_code,
        )
