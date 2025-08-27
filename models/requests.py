from pydantic import BaseModel, Field
from typing import Optional

class CalculatorRequest(BaseModel):
    """계산기 요청 모델"""
    a: float = Field(..., description="첫 번째 숫자")
    b: float = Field(..., description="두 번째 숫자")
    operation: str = Field(..., description="연산자 (add, subtract, multiply, divide)")

class BatchCalculatorRequest(BaseModel):
    """배치 계산 요청 모델"""
    operations: list[CalculatorRequest] = Field(..., description="계산할 연산들의 리스트")

class HealthCheckRequest(BaseModel):
    """헬스체크 요청 모델"""
    service: Optional[str] = Field(None, description="체크할 서비스명") 