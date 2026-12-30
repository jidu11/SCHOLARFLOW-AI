
from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    """
    Validates a research request submitted by a university user.
    """

    question: str = Field(
        min_length=10,
        max_length=2000,
        description="The research question",
    )

    language: str = Field(
        default="English",
        min_length=2,
        max_length=30,
    )

    research_type: str = Field(
        default="literature_review",
        min_length=3,
        max_length=50,
    )

class ResearchResponse(BaseModel): 
    """
        Define the structure of a research API response.
    """

    success: bool 

    message: str 

    research_status: str 

    question: str 

    language: str 

    research_type: str 

    
