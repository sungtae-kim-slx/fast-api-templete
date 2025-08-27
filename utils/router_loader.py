import os
import importlib
from pathlib import Path
from fastapi import APIRouter
import logging

logger = logging.getLogger(__name__)

def load_routers(routers_dir: str = "routers") -> list[APIRouter]:
    """
    routers 디렉토리에서 모든 라우터를 자동으로 로드합니다.
    
    Args:
        routers_dir: 라우터들이 있는 디렉토리 경로
        
    Returns:
        list[APIRouter]: 로드된 라우터들의 리스트
    """
    routers = []
    routers_path = Path(routers_dir)
    
    if not routers_path.exists():
        logger.warning(f"라우터 디렉토리가 존재하지 않습니다: {routers_dir}")
        return routers
    
    # __init__.py 파일을 제외한 모든 .py 파일을 찾습니다
    router_files = [
        f for f in routers_path.glob("*.py") 
        if f.name != "__init__.py" and f.name.endswith(".py")
    ]
    
    for router_file in router_files:
        try:
            # 모듈명 생성 (예: routers.calculator)
            module_name = f"{routers_dir}.{router_file.stem}"
            
            # 모듈 import
            module = importlib.import_module(module_name)
            
            # router 변수가 있는지 확인
            if hasattr(module, 'router'):
                router = getattr(module, 'router')
                if isinstance(router, APIRouter):
                    routers.append(router)
                    logger.info(f"라우터 로드됨: {module_name}")
                else:
                    logger.warning(f"router가 APIRouter 인스턴스가 아닙니다: {module_name}")
            else:
                logger.warning(f"router 변수를 찾을 수 없습니다: {module_name}")
                
        except ImportError as e:
            logger.error(f"라우터 import 실패: {router_file.name} - {e}")
        except Exception as e:
            logger.error(f"라우터 로드 중 오류 발생: {router_file.name} - {e}")
    
    logger.info(f"총 {len(routers)}개의 라우터가 로드되었습니다")
    return routers

def register_routers(app, routers_dir: str = "routers"):
    """
    앱에 모든 라우터를 등록합니다.
    
    Args:
        app: FastAPI 앱 인스턴스
        routers_dir: 라우터들이 있는 디렉토리 경로
    """
    routers = load_routers(routers_dir)
    
    for router in routers:
        app.include_router(router)
        logger.info(f"라우터 등록됨: {router.prefix}") 