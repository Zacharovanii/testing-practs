from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from fastapi import status


class APIResponse(JSONResponse):
    def __init__(
        self,
        *,
        success: bool,
        data=None,
        error=None,
        meta: dict | None = None,
        status_code: int = status.HTTP_200_OK,
        headers=None,
    ):
        super().__init__(
            content=jsonable_encoder(
                {
                    "success": success,
                    "data": data,
                    "error": error,
                    "meta": meta,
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
        meta: dict | None = None,
        status_code: int = status.HTTP_200_OK,
    ) -> "APIResponse":
        return cls(
            success=True,
            data=data,
            error=None,
            meta=meta,
            status_code=status_code,
        )

    @classmethod
    def fail(
        cls,
        *,
        message: str,
        code: str | None = None,
        meta: dict | None = None,
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ) -> "APIResponse":
        return cls(
            success=False,
            data=None,
            error={
                "message": message,
                "code": code,
            },
            meta=meta,
            status_code=status_code,
        )
