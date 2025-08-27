# FastAPI Template 사용 가이드

## 1. 설치 및 실행

### 의존성 설치

```bash
pip install -r requirements.txt
```

### 서버 실행

```bash
# 개발 모드 (자동 재시작)
uvicorn main:app --reload

# 프로덕션 모드
uvicorn main:app --host 0.0.0.0 --port 8000
```

### API 문서 확인

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 2. 새로운 API 추가하기

### 2.1 Core 클래스 생성

`core/` 폴더에 비즈니스 로직 클래스를 생성합니다.

예시: `core/text_processor.py`

```python
import logging

logger = logging.getLogger(__name__)

class TextProcessor:
    """텍스트 처리 클래스"""

    def __init__(self):
        self.supported_formats = ['uppercase', 'lowercase', 'title']

    def process_text(self, text: str, format_type: str) -> str:
        """텍스트를 지정된 형식으로 변환"""
        logger.info(f"텍스트 처리 요청: {format_type}")

        if format_type == 'uppercase':
            return text.upper()
        elif format_type == 'lowercase':
            return text.lower()
        elif format_type == 'title':
            return text.title()
        else:
            raise ValueError(f"지원하지 않는 형식: {format_type}")
```

### 2.2 데이터 모델 정의

`models/requests.py`에 요청 모델 추가:

```python
class TextProcessRequest(BaseModel):
    """텍스트 처리 요청 모델"""
    text: str = Field(..., description="처리할 텍스트")
    format_type: str = Field(..., description="변환 형식")
```

`models/responses.py`에 응답 모델 추가:

```python
class TextProcessResponse(BaseModel):
    """텍스트 처리 응답 모델"""
    original_text: str = Field(..., description="원본 텍스트")
    processed_text: str = Field(..., description="처리된 텍스트")
    format_type: str = Field(..., description="적용된 형식")
```

### 2.3 라우터 생성

`routers/text_processor.py` 생성:

```python
from fastapi import APIRouter, HTTPException
import logging

from models.requests import TextProcessRequest
from models.responses import TextProcessResponse
from core.text_processor import TextProcessor

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/text", tags=["text"])

text_processor = TextProcessor()

@router.post("/process", response_model=TextProcessResponse)
async def process_text(request: TextProcessRequest):
    """텍스트를 처리합니다."""
    try:
        logger.info(f"텍스트 처리 API 호출: {request.format_type}")
        processed_text = text_processor.process_text(request.text, request.format_type)

        return TextProcessResponse(
            original_text=request.text,
            processed_text=processed_text,
            format_type=request.format_type
        )
    except ValueError as e:
        logger.error(f"텍스트 처리 오류: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"예상치 못한 오류: {e}")
        raise HTTPException(status_code=500, detail="내부 서버 오류")
```

### 2.4 메인 앱에 라우터 등록

`main.py`에 라우터 import 및 등록:

```python
from routers import calculator, text_processor

# 라우터 등록
app.include_router(calculator.router)
app.include_router(text_processor.router)
```

## 3. 로깅 활용

### 로그 레벨 설정

- `logging.py`에서 로그 레벨을 조정할 수 있습니다.
- 기본값: INFO
- 개발 시: DEBUG
- 프로덕션: WARNING 또는 ERROR

### 로그 파일 확인

- 로그는 `logs/` 폴더에 날짜별로 저장됩니다.
- 예: `logs/api_20241201.log`

## 4. 에러 처리

### 커스텀 예외 처리

```python
from fastapi import HTTPException

# 400 Bad Request
raise HTTPException(status_code=400, detail="잘못된 요청")

# 404 Not Found
raise HTTPException(status_code=404, detail="리소스를 찾을 수 없습니다")

# 500 Internal Server Error
raise HTTPException(status_code=500, detail="내부 서버 오류")
```

## 5. 테스트

### API 테스트 실행

```bash
python test_api.py
```

### 새로운 API 테스트 추가

`test_api.py`에 새로운 테스트 케이스를 추가할 수 있습니다.

## 6. 배포 고려사항

### 환경 변수 설정

```bash
export ENVIRONMENT=production
export LOG_LEVEL=WARNING
```

### CORS 설정

프로덕션에서는 `main.py`의 CORS 설정을 수정하세요:

```python
allow_origins=["https://yourdomain.com"]  # 특정 도메인만 허용
```

### 보안 설정

- API 키 인증 추가
- Rate limiting 설정
- 입력 데이터 검증 강화

## 7. 모니터링

### 헬스체크 엔드포인트

- `/health`: 전체 서비스 상태 확인
- `/calculator/health`: 계산기 서비스 상태 확인

### 로그 모니터링

- 애플리케이션 로그 확인
- 에러 로그 추적
- 성능 메트릭 수집
