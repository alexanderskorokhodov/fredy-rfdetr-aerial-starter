from pathlib import Path

from pydantic import BaseModel, Field


class PipelineConfig(BaseModel):
    input_path: Path = Field(..., description="Image or video path to process.")
    output_dir: Path = Field(default=Path("outputs"), description="Directory for reports and annotated media.")
    use_case: str = Field(default="traffic-monitoring", description="Use-case slug for configs and reports.")
    confidence_threshold: float = Field(default=0.5, ge=0.0, le=1.0)
    enable_tracking: bool = False
    save_json: bool = False
    save_video: bool = False

    class Config:
        arbitrary_types_allowed = True

    def ensure_output_dir(self) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        return self.output_dir

