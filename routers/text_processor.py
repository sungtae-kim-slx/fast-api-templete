from fastapi import APIRouter
from typing import List, Dict, Any
import logging

from core.text_processor import TextProcessor
from utils.exceptions import BusinessLogicError
from utils.response import success_response

logger = logging.getLogger(__name__)

# 라우터 생성
router = APIRouter(prefix="/text", tags=["text"])

# 텍스트 처리기 인스턴스 생성
text_processor = TextProcessor()

@router.post("/process")
async def process_text(text: str, format_type: str):
    """
    텍스트를 처리합니다.
    
    - **text**: 처리할 텍스트
    - **format_type**: 처리 형식 (uppercase, lowercase, title, reverse, word_count, char_count)
    """
    try:
        logger.info(f"텍스트 처리 API 호출: {format_type}")
        result = text_processor.process_text(text, format_type)
        return success_response(
            message="텍스트 처리 완료",
            data=result
        )
    except ValueError as e:
        logger.error(f"텍스트 처리 오류: {e}")
        raise BusinessLogicError(str(e), "process_text")
    except Exception as e:
        logger.error(f"예상치 못한 오류: {e}")
        raise BusinessLogicError("텍스트 처리 중 오류가 발생했습니다", "process_text")

@router.post("/batch")
async def batch_process_text(texts: List[Dict[str, str]]):
    """
    여러 텍스트를 배치로 처리합니다.
    
    - **texts**: 처리할 텍스트들의 리스트 [{"text": "...", "format_type": "..."}]
    """
    try:
        logger.info(f"배치 텍스트 처리 API 호출: {len(texts)}개")
        results = text_processor.batch_process(texts)
        
        return success_response(
            message="배치 텍스트 처리 완료",
            data={
                "results": results,
                "total_count": len(results)
            }
        )
    except ValueError as e:
        logger.error(f"배치 텍스트 처리 오류: {e}")
        raise BusinessLogicError(str(e), "batch_process_text")
    except Exception as e:
        logger.error(f"배치 텍스트 처리 예상치 못한 오류: {e}")
        raise BusinessLogicError("배치 텍스트 처리 중 오류가 발생했습니다", "batch_process_text")

@router.get("/formats")
async def get_supported_formats():
    """
    지원하는 텍스트 처리 형식 목록을 반환합니다.
    """
    try:
        formats = text_processor.get_supported_formats()
        logger.info(f"지원 형식 조회: {formats}")
        
        return success_response(
            message="지원하는 텍스트 처리 형식 목록",
            data=formats
        )
    except Exception as e:
        logger.error(f"형식 목록 조회 오류: {e}")
        raise BusinessLogicError("형식 목록 조회 중 오류가 발생했습니다", "get_formats")

@router.get("/health")
async def health_check():
    """
    텍스트 처리 서비스의 상태를 확인합니다.
    """
    try:
        logger.info("텍스트 처리 헬스체크 요청")
        
        # 간단한 처리로 서비스 상태 확인
        test_result = text_processor.process_text("hello world", "uppercase")
        
        return success_response(
            message="텍스트 처리 서비스가 정상 작동 중입니다",
            data={
                "status": "healthy",
                "test_processing": test_result
            }
        )
    except Exception as e:
        logger.error(f"텍스트 처리 헬스체크 실패: {e}")
        raise BusinessLogicError("텍스트 처리 서비스 상태 불량", "health_check") 