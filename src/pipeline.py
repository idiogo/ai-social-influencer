"""Main pipeline orchestrator for video generation."""

import json
from pathlib import Path
from typing import Optional
from datetime import datetime

from config.settings import settings
from src.models.content import Script
from src.agents.research_agent import ResearchAgent
from src.services.voice_service import VoiceService
from src.services.avatar_service import AvatarService
from src.services.graphics_service import GraphicsService
from src.services.video_service import VideoService


class VideoPipeline:
    """Orchestrates the complete video generation pipeline."""

    def __init__(self):
        """Initialize the pipeline with all necessary services."""
        self.research_agent = ResearchAgent()
        self.voice_service = VoiceService()
        self.avatar_service = AvatarService()
        self.graphics_service = GraphicsService()
        self.video_service = VideoService()

    def generate_video(
        self,
        topic: str,
        target_duration: int = 120,
        tone: str = "informative",
        save_script: bool = True,
        add_intro_outro: bool = True
    ) -> Path:
        """Generate a complete video from a topic.

        Args:
            topic: The topic to create a video about
            target_duration: Target video duration in seconds
            tone: Tone of the video
            save_script: Whether to save the generated script
            add_intro_outro: Whether to add intro and outro

        Returns:
            Path to the final video
        """
        print(f"🎬 Starting video generation for topic: {topic}")

        # Step 1: Research and create script
        print("📝 Step 1/5: Researching topic and creating script...")
        script = self.research_agent.research_and_create_script(
            topic=topic,
            target_duration=target_duration,
            tone=tone,
            include_graphics=True
        )

        if save_script:
            self._save_script(script)

        print(f"   ✓ Script created: '{script.title}'")

        # Step 2: Generate graphics
        print("📊 Step 2/5: Generating graphics...")
        all_graphics = []
        for segment in script.segments:
            all_graphics.extend(segment.graphics)

        graphic_paths = []
        if all_graphics:
            for i, graphic_spec in enumerate(all_graphics):
                filename = f"{self._get_timestamp()}_{i:03d}.png"
                path = self.graphics_service.generate_graphic(graphic_spec, filename)
                graphic_paths.append((path, graphic_spec.timestamp, graphic_spec.duration))
                print(f"   ✓ Generated graphic: {graphic_spec.title}")
        else:
            print("   ℹ No graphics to generate")

        # Step 3: Generate audio
        print("🎤 Step 3/5: Generating voiceover...")
        script_text = script.get_full_text()
        audio_filename = f"{self._get_timestamp()}_audio.mp3"
        audio_path = self.voice_service.generate_audio(
            text=script_text,
            output_filename=audio_filename
        )
        print(f"   ✓ Audio generated: {audio_path.name}")

        # Step 4: Generate avatar video
        print("🎭 Step 4/5: Generating avatar video...")
        avatar_filename = f"{self._get_timestamp()}_avatar.mp4"
        avatar_video_path = self.avatar_service.generate_avatar_video(
            audio_path=audio_path,
            output_filename=avatar_filename
        )
        print(f"   ✓ Avatar video generated: {avatar_video_path.name}")

        # Step 5: Compose final video
        print("🎞️  Step 5/5: Composing final video...")
        final_filename = f"{self._get_timestamp()}_final.mp4"
        final_video_path = self.video_service.compose_final_video(
            avatar_video_path=avatar_video_path,
            graphics_paths=graphic_paths,
            output_filename=final_filename,
            add_intro=add_intro_outro,
            add_outro=add_intro_outro
        )
        print(f"   ✓ Final video composed: {final_video_path.name}")

        print(f"\n✅ Video generation complete!")
        print(f"📹 Output: {final_video_path}")

        return final_video_path

    def _save_script(self, script: Script) -> Path:
        """Save script to JSON file.

        Args:
            script: Script object to save

        Returns:
            Path to saved script
        """
        script_dir = settings.output_dir / "scripts"
        script_path = script_dir / f"{self._get_timestamp()}_script.json"

        with open(script_path, 'w', encoding='utf-8') as f:
            json.dump(script.model_dump(), f, indent=2, ensure_ascii=False, default=str)

        return script_path

    def _get_timestamp(self) -> str:
        """Get current timestamp for file naming.

        Returns:
            Timestamp string
        """
        return datetime.now().strftime("%Y%m%d_%H%M%S")


def main():
    """Main entry point for the pipeline."""
    import argparse

    parser = argparse.ArgumentParser(description='AI Social Influencer Video Generator')
    parser.add_argument('topic', type=str, help='Topic for the video')
    parser.add_argument('--duration', type=int, default=120, help='Target duration in seconds')
    parser.add_argument('--tone', type=str, default='informative', help='Tone of the video')
    parser.add_argument('--no-intro-outro', action='store_true', help='Skip intro and outro')

    args = parser.parse_args()

    pipeline = VideoPipeline()
    video_path = pipeline.generate_video(
        topic=args.topic,
        target_duration=args.duration,
        tone=args.tone,
        add_intro_outro=not args.no_intro_outro
    )

    print(f"\n🎉 Success! Video saved to: {video_path}")


if __name__ == "__main__":
    main()
