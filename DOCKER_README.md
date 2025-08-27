# Docker 사용 가이드

이 문서는 FastAPI 템플릿을 Docker로 실행하는 방법을 설명합니다.

## 사전 요구사항

- Docker
- Docker Compose

## 빠른 시작

### 1. 프로덕션 환경 실행

```bash
# 이미지 빌드 및 컨테이너 실행
docker-compose up --build

# 백그라운드에서 실행
docker-compose up -d --build
```

### 2. 개발 환경 실행

```bash
# 개발 환경 프로필로 실행
docker-compose --profile dev up --build

# 백그라운드에서 실행
docker-compose --profile dev up -d --build
```

## 서비스 정보

### 프로덕션 서비스 (api)

- **포트**: 8000
- **환경**: production
- **디버그**: false
- **로그 레벨**: INFO

### 개발 서비스 (api-dev)

- **포트**: 8001
- **환경**: development
- **디버그**: true
- **로그 레벨**: DEBUG
- **볼륨 마운트**: 소스 코드 변경 시 자동 반영

## API 엔드포인트

서비스가 실행되면 다음 엔드포인트에 접근할 수 있습니다:

- **API 문서**: http://localhost:8000/docs (프로덕션) 또는 http://localhost:8001/docs (개발)
- **ReDoc 문서**: http://localhost:8000/redoc (프로덕션) 또는 http://localhost:8001/redoc (개발)
- **헬스체크**: http://localhost:8000/health (프로덕션) 또는 http://localhost:8001/health (개발)
- **루트**: http://localhost:8000/ (프로덕션) 또는 http://localhost:8001/ (개발)

## 유용한 명령어

### 컨테이너 관리

```bash
# 서비스 상태 확인
docker-compose ps

# 로그 확인
docker-compose logs api
docker-compose logs -f api  # 실시간 로그

# 서비스 중지
docker-compose down

# 서비스 재시작
docker-compose restart api

# 컨테이너 내부 접속
docker-compose exec api bash
```

### 이미지 관리

```bash
# 이미지 빌드만
docker-compose build

# 이미지 강제 재빌드
docker-compose build --no-cache

# 사용하지 않는 이미지 정리
docker system prune -a
```

## 환경 변수 설정

환경 변수를 변경하려면 `docker-compose.yaml` 파일의 `environment` 섹션을 수정하거나, `.env` 파일을 생성하여 설정할 수 있습니다.

### 주요 환경 변수

- `DEBUG`: 디버그 모드 (true/false)
- `HOST`: 서버 호스트 (기본값: 0.0.0.0)
- `PORT`: 서버 포트 (기본값: 8000)
- `LOG_LEVEL`: 로그 레벨 (DEBUG, INFO, WARNING, ERROR)
- `ALLOWED_ORIGINS`: CORS 허용 오리진

## 문제 해결

### 포트 충돌

포트 8000이나 8001이 이미 사용 중인 경우, `docker-compose.yaml` 파일에서 포트 매핑을 변경하세요.

### 권한 문제

Windows에서 권한 문제가 발생하는 경우, Docker Desktop 설정에서 파일 공유를 활성화하세요.

### 메모리 부족

컨테이너가 메모리 부족으로 종료되는 경우, Docker Desktop 설정에서 메모리 할당을 늘리세요.

## 로그 확인

로그는 `./logs` 디렉토리에 저장되며, 컨테이너와 볼륨으로 마운트됩니다.

```bash
# 로그 디렉토리 확인
ls -la logs/

# 실시간 로그 확인
docker-compose logs -f api
```
