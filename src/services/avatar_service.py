"""Avatar service for generating talking head videos."""

import time
import requests
from pathlib import Path
from typing import Optional

from config.settings import settings


class AvatarService:
    """Service for generating avatar videos with talking head."""

    def __init__(self, provider: Optional[str] = None):
        """Initialize the avatar service.

        Args:
            provider: Avatar provider to use. Defaults to settings.
        """
        self.provider = provider or settings.avatar_provider
        self.output_dir = settings.output_dir / "videos"

        if self.provider == "did":
            self.api_key = settings.did_api_key
            self.base_url = "https://api.d-id.com"
        elif self.provider == "heygen":
            self.api_key = settings.heygen_api_key
            self.base_url = "https://api.heygen.com"
        else:
            # For now, other providers would need implementation
            pass

    def generate_avatar_video(
        self,
        audio_path: Path,
        output_filename: str,
        avatar_config: Optional[dict] = None
    ) -> Path:
        """Generate avatar video with the given audio.

        Args:
            audio_path: Path to audio file
            output_filename: Output video filename
            avatar_config: Optional avatar configuration

        Returns:
            Path to generated video
        """
        output_path = self.output_dir / output_filename

        if self.provider == "did":
            return self._generate_did_video(audio_path, output_path, avatar_config)
        elif self.provider == "heygen":
            return self._generate_heygen_video(audio_path, output_path, avatar_config)
        else:
            # Fallback: create a simple video with static image
            return self._generate_simple_video(audio_path, output_path)

    def _generate_did_video(
        self,
        audio_path: Path,
        output_path: Path,
        avatar_config: Optional[dict]
    ) -> Path:
        """Generate video using D-ID API."""
        headers = {
            "Authorization": f"Basic {self.api_key}",
            "Content-Type": "application/json"
        }

        # Upload audio
        with open(audio_path, 'rb') as audio_file:
            audio_upload = requests.post(
                f"{self.base_url}/audios",
                headers=headers,
                files={"audio": audio_file}
            )
            audio_url = audio_upload.json()["url"]

        # Create talk
        talk_data = {
            "source_url": avatar_config.get("source_url", "https://d-id-public-bucket.s3.us-west-2.amazonaws.com/alice.jpg"),
            "script": {
                "type": "audio",
                "audio_url": audio_url
            },
            "config": {
                "fluent": True,
                "pad_audio": 0
            }
        }

        response = requests.post(
            f"{self.base_url}/talks",
            headers=headers,
            json=talk_data
        )

        talk_id = response.json()["id"]

        # Poll for completion
        while True:
            status_response = requests.get(
                f"{self.base_url}/talks/{talk_id}",
                headers=headers
            )
            status = status_response.json()["status"]

            if status == "done":
                video_url = status_response.json()["result_url"]
                break
            elif status == "error":
                raise Exception("Avatar video generation failed")

            time.sleep(5)

        # Download video
        video_data = requests.get(video_url)
        with open(output_path, 'wb') as f:
            f.write(video_data.content)

        return output_path

    def _generate_heygen_video(
        self,
        audio_path: Path,
        output_path: Path,
        avatar_config: Optional[dict]
    ) -> Path:
        """Generate video using HeyGen API."""
        # HeyGen implementation would go here
        # This is a placeholder
        raise NotImplementedError("HeyGen integration not yet implemented")

    def _generate_simple_video(
        self,
        audio_path: Path,
        output_path: Path
    ) -> Path:
        """Generate a simple video with static background and audio.

        This is a fallback when no avatar service is configured.
        """
        from moviepy.editor import AudioFileClip, ColorClip

        audio = AudioFileClip(str(audio_path))
        video = ColorClip(
            size=(1920, 1080),
            color=(33, 33, 33),
            duration=audio.duration
        )
        video = video.set_audio(audio)
        video.write_videofile(str(output_path), fps=24)

        return output_path
