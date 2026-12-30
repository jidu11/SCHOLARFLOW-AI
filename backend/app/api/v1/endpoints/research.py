from fastapi import APIRouter, HTTPException

from app.schemas.research import (
    ResearchRequest,
    ResearchResponse,
)

from app.services.research_service import (
    validate_research_request,
)


router = APIRouter()

@router.get("/{research_id}")
async def get_research(research_id: int):

    if research_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Research ID must be greater than zero.",
        )

    raise HTTPException(
        status_code=404,
        detail="Research record not found.",
    )


@router.post(
    "/validate",
    response_model=ResearchResponse,
)
async def validate_research(
    request: ResearchRequest,
):

    result = validate_research_request(request)

    return result 