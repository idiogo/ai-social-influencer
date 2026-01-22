"""Content data models."""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime


class GraphicSpec(BaseModel):
    """Specification for a graphic/chart to be generated."""

    type: str = Field(..., description="Type of graphic: bar, line, pie, scatter, etc.")
    title: str = Field(..., description="Title of the graphic")
    data: Dict[str, Any] = Field(..., description="Data for the graphic")
    timestamp: float = Field(..., description="When to show this graphic in the video (seconds)")
    duration: float = Field(default=5.0, description="How long to show the graphic (seconds)")
    style: Optional[Dict[str, Any]] = Field(default=None, description="Custom styling options")


class ScriptSegment(BaseModel):
    """A segment of the video script."""

    text: str = Field(..., description="The text to be spoken")
    duration: Optional[float] = Field(default=None, description="Estimated duration in seconds")
    graphics: List[GraphicSpec] = Field(default_factory=list, description="Graphics to show during this segment")
    notes: Optional[str] = Field(default=None, description="Production notes")


class Script(BaseModel):
    """Complete video script with metadata."""

    topic: str = Field(..., description="Main topic of the video")
    title: str = Field(..., description="Video title")
    description: str = Field(..., description="Video description")
    tags: List[str] = Field(default_factory=list, description="Video tags/keywords")
    segments: List[ScriptSegment] = Field(..., description="Script segments")
    estimated_duration: Optional[float] = Field(default=None, description="Total estimated duration")
    target_audience: Optional[str] = Field(default=None, description="Target audience")
    tone: str = Field(default="informative", description="Tone of the video")
    created_at: datetime = Field(default_factory=datetime.now)

    def get_full_text(self) -> str:
        """Get the complete script text."""
        return " ".join(segment.text for segment in self.segments)


class VideoMetadata(BaseModel):
    """Metadata for the final video."""

    title: str
    description: str
    tags: List[str]
    category: Optional[str] = None
    language: str = "pt-BR"
    privacy: str = "private"  # private, unlisted, public
    thumbnail_path: Optional[str] = None
    scheduled_publish: Optional[datetime] = None
