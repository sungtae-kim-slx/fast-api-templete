from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from datetime import datetime

# 설정 및 유틸리티 import
from config import settings
from utils.router_loader import register_routers
from utils.exceptions import BaseAPIException
from utils.response import APIResponse

# 로깅 설정 초기화
try:
    from logger_config import setup_logging
    setup_logging()
    logger = logging.getLogger(__name__)
except Exception as e:
    # 로깅 설정 실패 시 기본 로깅 사용
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    logger.warning(f"로깅 설정 실패, 기본 로깅 사용: {e}")

# FastAPI 앱 생성
app = FastAPI(
    title=settings.APP_NAME,
    description="FastAPI를 쉽게 구현할 수 있는 템플릿입니다.",
    version=settings.APP_VERSION,
    docs_url=settings.DOCS_URL,
    redoc_url=settings.REDOC_URL,
    debug=settings.DEBUG
)

# CORS 미들웨어 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=settings.ALLOWED_METHODS,
    allow_headers=settings.ALLOWED_HEADERS,
)

# 라우터 자동 등록
register_routers(app)

@app.get("/")
async def root():
    """루트 엔드포인트"""
    return {
        "message": f"{settings.APP_NAME}에 오신 것을 환영합니다!",
        "version": settings.APP_VERSION,
        "docs": settings.DOCS_URL,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/health")
async def health_check():
    """전체 서비스 헬스체크"""
    try:
        logger.info("전체 서비스 헬스체크 요청")
        
        return {
            "status": "healthy",
            "app_name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "timestamp": datetime.now().isoformat(),
            "environment": "development" if settings.DEBUG else "production"
        }
    except Exception as e:
        logger.error(f"헬스체크 실패: {e}")
        raise HTTPException(status_code=503, detail="서비스 상태 불량")

@app.exception_handler(BaseAPIException)
async def api_exception_handler(request, exc: BaseAPIException):
    """API 예외 핸들러"""
    logger.error(f"API 예외 발생: {exc.detail}")
    body = APIResponse(
        success=False,
        message=exc.detail,
        error_code=exc.error_code,
        extra=exc.extra_data
    ).model_dump()
    return JSONResponse(status_code=exc.status_code, content=body)

@app.exception_handler(404)
async def not_found_handler(request, exc):
    """404 에러 핸들러"""
    body = APIResponse(
        success=False,
        message="요청한 리소스를 찾을 수 없습니다",
        error_code="NOT_FOUND",
        extra={"path": str(request.url.path)}
    ).model_dump()
    return JSONResponse(status_code=404, content=body)

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """500 에러 핸들러"""
    logger.error(f"내부 서버 오류: {exc}")
    body = APIResponse(
        success=False,
        message="내부 서버 오류가 발생했습니다",
        error_code="INTERNAL_SERVER_ERROR"
    ).model_dump()
    return JSONResponse(status_code=500, content=body)

if __name__ == "__main__":
    import uvicorn
    logger.info(f"{settings.APP_NAME} 서버 시작")
    uvicorn.run(
        app, 
        host=settings.HOST, 
        port=settings.PORT,
        log_level=settings.LOG_LEVEL.lower()
    ) 