# FastAPI Template

이 템플릿은 FastAPI를 쉽게 구현하고 확장할 수 있도록 설계된 완전한 기본 구조를 제공합니다.

## ✨ 주요 특징

- **🚀 자동 라우터 등록**: 새로운 라우터를 추가하면 자동으로 인식됩니다
- **⚙️ 환경별 설정 관리**: 개발/프로덕션 환경에 따른 설정 분리
- **🛡️ 표준화된 에러 처리**: 일관된 에러 응답 형식
- **📝 자동 로깅**: 모든 API 호출과 에러가 자동으로 로깅됩니다
- **🔧 확장 가능한 구조**: 새로운 기능을 쉽게 추가할 수 있습니다

## 📁 구조

```
api-templete/
├── config.py            # 환경별 설정 관리
├── main.py              # FastAPI 애플리케이션 진입점
├── logging.py           # 로깅 설정
├── requirements.txt     # 의존성 패키지
├── env.example          # 환경 변수 예시
├── test_api.py          # API 테스트 스크립트
├── USAGE_GUIDE.md       # 상세 사용 가이드
├── core/                # 핵심 비즈니스 로직
│   ├── __init__.py
│   ├── calculator.py    # 예시: 사칙연산 클래스
│   └── text_processor.py # 예시: 텍스트 처리 클래스
├── models/              # 입출력 데이터 모델
│   ├── __init__.py
│   ├── requests.py      # 요청 데이터 모델
│   └── responses.py     # 응답 데이터 모델
├── routers/             # API 엔드포인트 (자동 등록)
│   ├── __init__.py
│   ├── calculator.py    # 계산기 라우터
│   └── text_processor.py # 텍스트 처리 라우터
├── utils/               # 공통 유틸리티
│   ├── __init__.py
│   ├── exceptions.py    # 커스텀 예외 클래스
│   ├── response.py      # 표준 응답 형식
│   └── router_loader.py # 라우터 자동 로더
└── logs/                # 로그 파일 저장소 (자동 생성)
```

## 🚀 빠른 시작

### 1. 설치 및 실행

```bash
# 의존성 설치
pip install -r requirements.txt

# 환경 변수 설정 (선택사항)
cp env.example .env

# 서버 실행
uvicorn main:app --reload
```

### 2. API 문서 확인

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### 3. API 테스트

```bash
python test_api.py
```

## 🔧 새로운 API 추가하기

### 1단계: Core 클래스 생성

`core/my_service.py` 파일 생성:

```python
import logging

logger = logging.getLogger(__name__)

class MyService:
    def __init__(self):
        self.name = "My Service"

    def process_data(self, data: str) -> dict:
        logger.info(f"데이터 처리: {data}")
        return {"result": f"처리된 {data}"}
```

### 2단계: 라우터 생성

`routers/my_service.py` 파일 생성:

```python
from fastapi import APIRouter
import logging

from core.my_service import MyService
from utils.exceptions import BusinessLogicError
from utils.response import success_response

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/my-service", tags=["my-service"])
service = MyService()

@router.post("/process")
async def process_data(data: str):
    try:
        result = service.process_data(data)
        return success_response("처리 완료", result)
    except Exception as e:
        raise BusinessLogicError(str(e), "process_data")
```

### 3단계: 완료! 🎉

새로운 API가 자동으로 등록되어 사용할 수 있습니다!

## 📊 제공되는 API

### 계산기 API (`/calculator`)

- `POST /calculator/calculate` - 단일 계산
- `POST /calculator/batch` - 배치 계산
- `GET /calculator/operations` - 지원 연산자 목록
- `GET /calculator/health` - 서비스 상태 확인

### 텍스트 처리 API (`/text`)

- `POST /text/process` - 텍스트 처리
- `POST /text/batch` - 배치 텍스트 처리
- `GET /text/formats` - 지원 형식 목록
- `GET /text/health` - 서비스 상태 확인

## 🛠️ 설정

### 환경 변수

`.env` 파일을 생성하여 설정을 커스터마이즈할 수 있습니다:

```bash
# 애플리케이션 설정
APP_NAME=My FastAPI App
APP_VERSION=1.0.0
DEBUG=true

# 서버 설정
HOST=0.0.0.0
PORT=8000

# 로깅 설정
LOG_LEVEL=INFO
```

## 📝 로깅

- 로그는 `logs/` 폴더에 날짜별로 저장됩니다
- 콘솔과 파일에 동시에 출력됩니다
- 로그 레벨은 환경 변수로 조정 가능합니다

## 🔒 보안

- CORS 설정이 포함되어 있습니다
- 프로덕션에서는 `ALLOWED_ORIGINS`를 특정 도메인으로 제한하세요
- 표준화된 에러 처리로 민감한 정보 노출을 방지합니다

## 📚 더 자세한 정보

- [사용 가이드](USAGE_GUIDE.md) - 상세한 사용법과 예시
- [API 문서](http://localhost:8000/docs) - 실시간 API 문서
