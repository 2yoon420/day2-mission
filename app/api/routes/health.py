from datetime import UTC, datetime

from fastapi import APIRouter, Request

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
        "status": "healthy",
        "timestamp": datetime.now(UTC).isoformat(),
        "service": "lumi-agent",
        "version": request.app.version,
    }
