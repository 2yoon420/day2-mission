"""
서버 상태 확인 엔드포인트

Production 환경에서 필수적인 헬스체크 API입니다.
로드밸런서, 쿠버네티스 등에서 서버 상태를 확인할 때 사용합니다.

엔드포인트:
    GET /health/         - 기본 헬스체크
    GET /health/ready    - 준비 상태 확인 (DB 연결 등)
"""

from datetime import datetime

from fastapi import APIRouter
from fastapi import Request
from datetime import datetime, timezone

from app.core.config import settings

# TODO 1: APIRouter 인스턴스 생성
router = APIRouter()

# TODO 2: 헬스체크 엔드포인트 구현
@router.get("/")
async def health_check(request: Request) -> dict:
    """
    기본 헬스체크

    서버가 정상적으로 응답하는지 확인합니다.
    Docker HEALTHCHECK, docker-compose, CD 파이프라인에서 호출합니다.
    """
    return {
        "status": "ok",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "version": request.app.version,
    }
