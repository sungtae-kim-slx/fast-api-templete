from pydantic import BaseModel, Field
from typing import List, Optional, Any

class CalculatorResponse(BaseModel):
    """계산기 응답 모델"""
    result: float = Field(..., description="계산 결과")
    operation: str = Field(..., description="수행된 연산")
    a: float = Field(..., description="첫 번째 숫자")
    b: float = Field(..., description="두 번째 숫자")

class BatchCalculatorResponse(BaseModel):
    """배치 계산 응답 모델"""
    results: List[CalculatorResponse] = Field(..., description="계산 결과들의 리스트")
    total_count: int = Field(..., description="총 계산 개수")

class ErrorResponse(BaseModel):
    """에러 응답 모델"""
    error: str = Field(..., description="에러 메시지")
    detail: Optional[str] = Field(None, description="상세 에러 정보")

class HealthCheckResponse(BaseModel):
    """헬스체크 응답 모델"""
    status: str = Field(..., description="서비스 상태")
    timestamp: str = Field(..., description="체크 시간")
    service: Optional[str] = Field(None, description="체크된 서비스명")

class SuccessResponse(BaseModel):
    """성공 응답 모델"""
    message: str = Field(..., description="성공 메시지")
    data: Optional[Any] = Field(None, description="응답 데이터") 