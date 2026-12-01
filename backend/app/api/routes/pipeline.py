from fastapi import APIRouter

from app.services.pipeline import PipelineService


router = APIRouter()

pipeline_service = PipelineService()


@router.get("/status")
def get_pipeline_status():
    return pipeline_service.get_status()