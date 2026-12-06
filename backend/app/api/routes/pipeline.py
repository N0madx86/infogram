from fastapi import APIRouter, HTTPException

from app.services.pipeline import PipelineService


router = APIRouter()

pipeline_service = PipelineService()


@router.get("/status")
def get_pipeline_status():
    return pipeline_service.get_status()


@router.post("/run")
def run_pipeline():
    try:
        return pipeline_service.run_pipeline()

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )