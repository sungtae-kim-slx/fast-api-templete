import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class TextProcessor:
    """텍스트 처리 클래스 - 새로운 API 예시"""
    
    def __init__(self):
        self.supported_formats = {
            'uppercase': self._to_uppercase,
            'lowercase': self._to_lowercase,
            'title': self._to_title,
            'reverse': self._reverse,
            'word_count': self._word_count,
            'char_count': self._char_count
        }
    
    def process_text(self, text: str, format_type: str) -> Dict[str, Any]:
        """
        텍스트를 지정된 형식으로 처리합니다.
        
        Args:
            text: 처리할 텍스트
            format_type: 처리 형식
            
        Returns:
            Dict[str, Any]: 처리 결과
            
        Raises:
            ValueError: 지원하지 않는 형식일 때
        """
        logger.info(f"텍스트 처리 요청: {format_type}")
        
        if format_type not in self.supported_formats:
            raise ValueError(f"지원하지 않는 형식입니다: {format_type}")
        
        try:
            result = self.supported_formats[format_type](text)
            logger.info(f"텍스트 처리 완료: {format_type}")
            
            return {
                "original_text": text,
                "processed_text": result,
                "format_type": format_type
            }
        except Exception as e:
            logger.error(f"텍스트 처리 중 오류 발생: {e}")
            raise
    
    def batch_process(self, texts: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """
        여러 텍스트를 배치로 처리합니다.
        
        Args:
            texts: 처리할 텍스트들의 리스트 [{"text": "...", "format_type": "..."}]
            
        Returns:
            List[Dict[str, Any]]: 처리 결과들의 리스트
        """
        logger.info(f"배치 텍스트 처리 요청: {len(texts)}개")
        
        results = []
        for i, text_data in enumerate(texts):
            try:
                result = self.process_text(text_data["text"], text_data["format_type"])
                results.append(result)
                logger.info(f"배치 처리 {i+1}/{len(texts)} 완료")
            except Exception as e:
                logger.error(f"배치 처리 {i+1}/{len(texts)} 실패: {e}")
                raise
        
        logger.info(f"배치 텍스트 처리 완료: {len(results)}개 성공")
        return results
    
    def get_supported_formats(self) -> List[str]:
        """지원하는 형식 목록을 반환합니다."""
        return list(self.supported_formats.keys())
    
    def _to_uppercase(self, text: str) -> str:
        """대문자로 변환"""
        return text.upper()
    
    def _to_lowercase(self, text: str) -> str:
        """소문자로 변환"""
        return text.lower()
    
    def _to_title(self, text: str) -> str:
        """제목 형식으로 변환"""
        return text.title()
    
    def _reverse(self, text: str) -> str:
        """텍스트 뒤집기"""
        return text[::-1]
    
    def _word_count(self, text: str) -> int:
        """단어 수 세기"""
        return len(text.split())
    
    def _char_count(self, text: str) -> int:
        """문자 수 세기 (공백 제외)"""
        return len(text.replace(" ", "")) 