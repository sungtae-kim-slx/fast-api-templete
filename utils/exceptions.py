from fastapi import HTTPException
from typing import Optional, Any, Dict

class BaseAPIException(HTTPException):
    """기본 API 예외 클래스"""
    
    def __init__(
        self,
        status_code: int,
        detail: str,
        error_code: Optional[str] = None,
        extra_data: Optional[Dict[str, Any]] = None
    ):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code
        self.extra_data = extra_data or {}

class ValidationError(BaseAPIException):
    """검증 오류"""
    
    def __init__(self, detail: str, field: Optional[str] = None):
        super().__init__(
            status_code=400,
            detail=detail,
            error_code="VALIDATION_ERROR",
            extra_data={"field": field} if field else {}
        )

class NotFoundError(BaseAPIException):
    """리소스를 찾을 수 없음"""
    
    def __init__(self, resource: str, resource_id: Optional[str] = None):
        detail = f"{resource}을(를) 찾을 수 없습니다"
        if resource_id:
            detail += f" (ID: {resource_id})"
        
        super().__init__(
            status_code=404,
            detail=detail,
            error_code="NOT_FOUND",
            extra_data={"resource": resource, "resource_id": resource_id}
        )

class BusinessLogicError(BaseAPIException):
    """비즈니스 로직 오류"""
    
    def __init__(self, detail: str, operation: Optional[str] = None):
        super().__init__(
            status_code=400,
            detail=detail,
            error_code="BUSINESS_LOGIC_ERROR",
            extra_data={"operation": operation} if operation else {}
        )

class InternalServerError(BaseAPIException):
    """내부 서버 오류"""
    
    def __init__(self, detail: str = "내부 서버 오류가 발생했습니다"):
        super().__init__(
            status_code=500,
            detail=detail,
            error_code="INTERNAL_SERVER_ERROR"
        ) 