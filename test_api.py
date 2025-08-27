import requests
import json

# API 기본 URL
BASE_URL = "http://localhost:8000"

def test_calculator_api():
    """계산기 API 테스트"""
    
    print("=== FastAPI Template 테스트 ===\n")
    
    # 1. 루트 엔드포인트 테스트
    print("1. 루트 엔드포인트 테스트")
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"   상태 코드: {response.status_code}")
        print(f"   응답: {response.json()}\n")
    except Exception as e:
        print(f"   오류: {e}\n")
    
    # 2. 헬스체크 테스트
    print("2. 헬스체크 테스트")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"   상태 코드: {response.status_code}")
        print(f"   응답: {response.json()}\n")
    except Exception as e:
        print(f"   오류: {e}\n")
    
    # 3. 지원 연산자 조회 테스트
    print("3. 지원 연산자 조회 테스트")
    try:
        response = requests.get(f"{BASE_URL}/calculator/operations")
        print(f"   상태 코드: {response.status_code}")
        print(f"   응답: {response.json()}\n")
    except Exception as e:
        print(f"   오류: {e}\n")
    
    # 4. 단일 계산 테스트
    print("4. 단일 계산 테스트")
    test_cases = [
        {"a": 10, "b": 5, "operation": "add"},
        {"a": 10, "b": 5, "operation": "subtract"},
        {"a": 10, "b": 5, "operation": "multiply"},
        {"a": 10, "b": 5, "operation": "divide"},
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        try:
            response = requests.post(
                f"{BASE_URL}/calculator/calculate",
                json=test_case
            )
            print(f"   테스트 {i}: {test_case['a']} {test_case['operation']} {test_case['b']}")
            print(f"   상태 코드: {response.status_code}")
            print(f"   응답: {response.json()}")
        except Exception as e:
            print(f"   오류: {e}")
        print()
    
    # 5. 배치 계산 테스트
    print("5. 배치 계산 테스트")
    batch_operations = {
        "operations": [
            {"a": 10, "b": 5, "operation": "add"},
            {"a": 20, "b": 3, "operation": "multiply"},
            {"a": 100, "b": 4, "operation": "divide"},
        ]
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/calculator/batch",
            json=batch_operations
        )
        print(f"   상태 코드: {response.status_code}")
        print(f"   응답: {json.dumps(response.json(), indent=2)}\n")
    except Exception as e:
        print(f"   오류: {e}\n")
    
    # 6. 에러 케이스 테스트
    print("6. 에러 케이스 테스트")
    error_cases = [
        {"a": 10, "b": 0, "operation": "divide"},  # 0으로 나누기
        {"a": 10, "b": 5, "operation": "invalid"},  # 잘못된 연산자
    ]
    
    for i, test_case in enumerate(error_cases, 1):
        try:
            response = requests.post(
                f"{BASE_URL}/calculator/calculate",
                json=test_case
            )
            print(f"   에러 테스트 {i}: {test_case}")
            print(f"   상태 코드: {response.status_code}")
            print(f"   응답: {response.json()}")
        except Exception as e:
            print(f"   오류: {e}")
        print()

if __name__ == "__main__":
    test_calculator_api() 