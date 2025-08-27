import logging
import os
from datetime import datetime
from pathlib import Path

def setup_logging():
    """로깅 설정을 초기화합니다."""
    
    try:
        # logs 폴더 생성
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        # 로그 파일명 설정 (날짜별)
        today = datetime.now().strftime("%Y%m%d")
        log_file = log_dir / f"api_{today}.log"
        
        # 로거 설정
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()  # 콘솔 출력
            ]
        )
        
        # FastAPI 로거 설정
        uvicorn_logger = logging.getLogger("uvicorn")
        uvicorn_logger.setLevel(logging.INFO)
        
        return logging.getLogger(__name__)
    except Exception as e:
        # 로깅 설정 실패 시 기본 설정
        logging.basicConfig(level=logging.INFO)
        return logging.getLogger(__name__)

# 전역 로거 인스턴스 (안전하게 생성)
try:
    logger = setup_logging()
except Exception as e:
    # 최후의 수단으로 기본 로깅 사용
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__) 