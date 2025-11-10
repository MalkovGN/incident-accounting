from fastapi import Request
from fastapi.responses import JSONResponse


async def internal_error_handler(request: Request, exception: Exception) -> JSONResponse:

    return JSONResponse(
        status_code=500,
        content={
            "status": False,
            "status_code": 500,
            "error": {
                "type": "InternalServerError",
                "message": "Произошла внутренняя ошибка сервера. Попробуйте позже.",
                "reason": "Непредвиденная ошибка",
            },
        },
    )
