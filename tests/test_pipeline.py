"""Tests for the video generation pipeline."""

import pytest
from pathlib import Path
from unittest.mock import Mock, patch

from src.models.content import Script, ScriptSegment
from src.pipeline import VideoPipeline


class TestVideoPipeline:
    """Tests for VideoPipeline class."""

    def test_pipeline_initialization(self):
        """Test that pipeline initializes correctly."""
        pipeline = VideoPipeline()

        assert pipeline.research_agent is not None
        assert pipeline.voice_service is not None
        assert pipeline.avatar_service is not None
        assert pipeline.graphics_service is not None
        assert pipeline.video_service is not None

    def test_get_timestamp(self):
        """Test timestamp generation."""
        pipeline = VideoPipeline()
        timestamp = pipeline._get_timestamp()

        assert len(timestamp) == 15  # Format: YYYYMMDD_HHMMSS
        assert timestamp[8] == '_'

    @patch('src.pipeline.ResearchAgent')
    def test_save_script(self, mock_research_agent):
        """Test script saving."""
        pipeline = VideoPipeline()

        script = Script(
            topic="Test Topic",
            title="Test Title",
            description="Test Description",
            segments=[
                ScriptSegment(text="Test segment")
            ]
        )

        script_path = pipeline._save_script(script)

        assert script_path.exists()
        assert script_path.suffix == '.json'

    # Note: Full integration tests would require API keys
    # These should be run separately with proper credentials
