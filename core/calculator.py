from typing import List
from models.requests import CalculatorRequest
from models.responses import CalculatorResponse
import logging

logger = logging.getLogger(__name__)

class Calculator:
    """사칙연산을 수행하는 계산기 클래스"""
    
    def __init__(self):
        self.supported_operations = {
            'add': self._add,
            'subtract': self._subtract,
            'multiply': self._multiply,
            'divide': self._divide
        }
    
    def calculate(self, a: float, b: float, operation: str) -> CalculatorResponse:
        """
        두 숫자에 대해 지정된 연산을 수행합니다.
        
        Args:
            a: 첫 번째 숫자
            b: 두 번째 숫자
            operation: 연산자 (add, subtract, multiply, divide)
            
        Returns:
            CalculatorResponse: 계산 결과
            
        Raises:
            ValueError: 지원하지 않는 연산자이거나 0으로 나누기 시도 시
        """
        logger.info(f"계산 요청: {a} {operation} {b}")
        
        if operation not in self.supported_operations:
            raise ValueError(f"지원하지 않는 연산자입니다: {operation}")
        
        try:
            result = self.supported_operations[operation](a, b)
            logger.info(f"계산 완료: {a} {operation} {b} = {result}")
            
            return CalculatorResponse(
                result=result,
                operation=operation,
                a=a,
                b=b
            )
        except Exception as e:
            logger.error(f"계산 중 오류 발생: {e}")
            raise
    
    def batch_calculate(self, operations: List[CalculatorRequest]) -> List[CalculatorResponse]:
        """
        여러 연산을 배치로 처리합니다.
        
        Args:
            operations: 계산할 연산들의 리스트
            
        Returns:
            List[CalculatorResponse]: 계산 결과들의 리스트
        """
        logger.info(f"배치 계산 요청: {len(operations)}개 연산")
        
        results = []
        for i, op in enumerate(operations):
            try:
                result = self.calculate(op.a, op.b, op.operation)
                results.append(result)
                logger.info(f"배치 계산 {i+1}/{len(operations)} 완료")
            except Exception as e:
                logger.error(f"배치 계산 {i+1}/{len(operations)} 실패: {e}")
                raise
        
        logger.info(f"배치 계산 완료: {len(results)}개 성공")
        return results
    
    def _add(self, a: float, b: float) -> float:
        """덧셈 연산"""
        return a + b
    
    def _subtract(self, a: float, b: float) -> float:
        """뺄셈 연산"""
        return a - b
    
    def _multiply(self, a: float, b: float) -> float:
        """곱셈 연산"""
        return a * b
    
    def _divide(self, a: float, b: float) -> float:
        """나눗셈 연산"""
        if b == 0:
            raise ValueError("0으로 나눌 수 없습니다.")
        return a / b
    
    def get_supported_operations(self) -> List[str]:
        """지원하는 연산자 목록을 반환합니다."""
        return list(self.supported_operations.keys()) 