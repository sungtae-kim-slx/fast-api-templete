from typing import Any, Optional, Dict, List
from datetime import datetime
from pydantic import BaseModel

class APIResponse(BaseModel):
    """표준 API 응답 형식"""
    
    success: bool
    message: str
    data: Optional[Any] = None
    timestamp: str = datetime.now().isoformat()
    error_code: Optional[str] = None
    extra: Optional[Dict[str, Any]] = None

def success_response(
    message: str = "성공",
    data: Any = None,
    extra: Optional[Dict[str, Any]] = None
) -> APIResponse:
    """성공 응답 생성"""
    return APIResponse(
        success=True,
        message=message,
        data=data,
        extra=extra
    )

def error_response(
    message: str,
    error_code: Optional[str] = None,
    extra: Optional[Dict[str, Any]] = None
) -> APIResponse:
    """에러 응답 생성"""
    return APIResponse(
        success=False,
        message=message,
        error_code=error_code,
        extra=extra
    )

def paginated_response(
    data: List[Any],
    total: int,
    page: int,
    size: int,
    message: str = "조회 성공"
) -> APIResponse:
    """페이지네이션 응답 생성"""
    return APIResponse(
        success=True,
        message=message,
        data=data,
        extra={
            "pagination": {
                "total": total,
                "page": page,
                "size": size,
                "total_pages": (total + size - 1) // size
            }
        }
    ) 