from fastapi import APIRouter
from typing import List
import logging

from models.requests import CalculatorRequest, BatchCalculatorRequest
from models.responses import CalculatorResponse, BatchCalculatorResponse
from core.calculator import Calculator
from utils.exceptions import BusinessLogicError
from utils.response import success_response, error_response

logger = logging.getLogger(__name__)

# 라우터 생성
router = APIRouter(prefix="/calculator", tags=["calculator"])

# 계산기 인스턴스 생성
calculator = Calculator()

@router.post("/calculate", response_model=CalculatorResponse)
async def calculate(request: CalculatorRequest):
    """
    단일 계산을 수행합니다.
    
    - **a**: 첫 번째 숫자
    - **b**: 두 번째 숫자  
    - **operation**: 연산자 (add, subtract, multiply, divide)
    """
    try:
        logger.info(f"계산 API 호출: {request.a} {request.operation} {request.b}")
        result = calculator.calculate(request.a, request.b, request.operation)
        return result
    except ValueError as e:
        logger.error(f"계산 오류: {e}")
        raise BusinessLogicError(str(e), "calculate")
    except Exception as e:
        logger.error(f"예상치 못한 오류: {e}")
        raise BusinessLogicError("계산 중 오류가 발생했습니다", "calculate")

@router.post("/batch", response_model=BatchCalculatorResponse)
async def batch_calculate(request: BatchCalculatorRequest):
    """
    여러 계산을 배치로 처리합니다.
    
    - **operations**: 계산할 연산들의 리스트
    """
    try:
        logger.info(f"배치 계산 API 호출: {len(request.operations)}개 연산")
        results = calculator.batch_calculate(request.operations)
        
        return BatchCalculatorResponse(
            results=results,
            total_count=len(results)
        )
    except ValueError as e:
        logger.error(f"배치 계산 오류: {e}")
        raise BusinessLogicError(str(e), "batch_calculate")
    except Exception as e:
        logger.error(f"배치 계산 예상치 못한 오류: {e}")
        raise BusinessLogicError("배치 계산 중 오류가 발생했습니다", "batch_calculate")

@router.get("/operations")
async def get_supported_operations():
    """
    지원하는 연산자 목록을 반환합니다.
    """
    try:
        operations = calculator.get_supported_operations()
        logger.info(f"지원 연산자 조회: {operations}")
        
        return success_response(
            message="지원하는 연산자 목록",
            data=operations
        )
    except Exception as e:
        logger.error(f"연산자 목록 조회 오류: {e}")
        raise BusinessLogicError("연산자 목록 조회 중 오류가 발생했습니다", "get_operations")

@router.get("/health")
async def health_check():
    """
    계산기 서비스의 상태를 확인합니다.
    """
    try:
        logger.info("계산기 헬스체크 요청")
        
        # 간단한 계산으로 서비스 상태 확인
        test_result = calculator.calculate(1, 1, "add")
        
        return success_response(
            message="계산기 서비스가 정상 작동 중입니다",
            data={
                "status": "healthy",
                "test_calculation": test_result.dict()
            }
        )
    except Exception as e:
        logger.error(f"계산기 헬스체크 실패: {e}")
        raise BusinessLogicError("계산기 서비스 상태 불량", "health_check") 