"""Video service for composing final videos."""

from pathlib import Path
from typing import List, Optional, Tuple
from moviepy.editor import (
    VideoFileClip,
    AudioFileClip,
    ImageClip,
    CompositeVideoClip,
    concatenate_videoclips
)

from config.settings import settings


class VideoService:
    """Service for composing and editing videos."""

    def __init__(self):
        """Initialize the video service."""
        self.output_dir = settings.output_dir / "videos"

    def compose_final_video(
        self,
        avatar_video_path: Path,
        graphics_paths: List[Tuple[Path, float, float]],
        output_filename: str,
        add_intro: bool = False,
        add_outro: bool = False
    ) -> Path:
        """Compose the final video with avatar and graphics.

        Args:
            avatar_video_path: Path to the avatar/main video
            graphics_paths: List of (graphic_path, start_time, duration) tuples
            output_filename: Output filename
            add_intro: Whether to add an intro
            add_outro: Whether to add an outro

        Returns:
            Path to final composed video
        """
        output_path = self.output_dir / output_filename

        # Load the main avatar video
        main_video = VideoFileClip(str(avatar_video_path))

        # Overlay graphics at specified times
        if graphics_paths:
            clips = [main_video]

            for graphic_path, start_time, duration in graphics_paths:
                graphic = ImageClip(str(graphic_path))
                graphic = graphic.set_duration(duration)
                graphic = graphic.set_start(start_time)
                # Position in bottom-right corner, scaled down
                graphic = graphic.resize(height=main_video.h // 3)
                graphic = graphic.set_position(("right", "bottom"))
                clips.append(graphic)

            final_video = CompositeVideoClip(clips)
        else:
            final_video = main_video

        # Add intro/outro if requested
        if add_intro or add_outro:
            segments = []

            if add_intro:
                intro = self._create_intro()
                segments.append(intro)

            segments.append(final_video)

            if add_outro:
                outro = self._create_outro()
                segments.append(outro)

            final_video = concatenate_videoclips(segments)

        # Write final video
        final_video.write_videofile(
            str(output_path),
            fps=24,
            codec='libx264',
            audio_codec='aac'
        )

        # Clean up
        main_video.close()
        if graphics_paths:
            for clip in clips[1:]:
                clip.close()

        return output_path

    def _create_intro(self, duration: float = 3.0) -> VideoFileClip:
        """Create a simple intro clip.

        Args:
            duration: Duration of intro in seconds

        Returns:
            Intro video clip
        """
        # For now, create a simple colored clip
        # In production, you'd use a pre-made intro video
        from moviepy.editor import ColorClip, TextClip, CompositeVideoClip

        background = ColorClip(
            size=(1920, 1080),
            color=(33, 150, 243),
            duration=duration
        )

        text = TextClip(
            "AI Influencer",
            fontsize=70,
            color='white',
            font='Arial-Bold'
        )
        text = text.set_position('center').set_duration(duration)

        return CompositeVideoClip([background, text])

    def _create_outro(self, duration: float = 3.0) -> VideoFileClip:
        """Create a simple outro clip.

        Args:
            duration: Duration of outro in seconds

        Returns:
            Outro video clip
        """
        from moviepy.editor import ColorClip, TextClip, CompositeVideoClip

        background = ColorClip(
            size=(1920, 1080),
            color=(33, 33, 33),
            duration=duration
        )

        text = TextClip(
            "Inscreva-se!",
            fontsize=60,
            color='white',
            font='Arial-Bold'
        )
        text = text.set_position('center').set_duration(duration)

        return CompositeVideoClip([background, text])

    def add_subtitles(
        self,
        video_path: Path,
        subtitle_text: str,
        output_filename: str
    ) -> Path:
        """Add subtitles to a video.

        Args:
            video_path: Path to input video
            subtitle_text: Subtitle text
            output_filename: Output filename

        Returns:
            Path to video with subtitles
        """
        # This is a simplified version
        # In production, you'd use a proper subtitle library
        output_path = self.output_dir / output_filename

        video = VideoFileClip(str(video_path))

        from moviepy.editor import TextClip, CompositeVideoClip

        subtitle = TextClip(
            subtitle_text,
            fontsize=30,
            color='white',
            bg_color='black',
            font='Arial'
        )
        subtitle = subtitle.set_position(('center', 'bottom')).set_duration(video.duration)

        final = CompositeVideoClip([video, subtitle])
        final.write_videofile(str(output_path), codec='libx264', audio_codec='aac')

        video.close()
        return output_path
