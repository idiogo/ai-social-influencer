"""Simple example of generating a video."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.pipeline import VideoPipeline


def main():
    """Generate a simple video about a topic."""

    # Initialize the pipeline
    pipeline = VideoPipeline()

    # Generate a video
    topic = "Como a Inteligência Artificial está transformando o mercado de trabalho"

    print("=" * 60)
    print("AI Social Influencer - Simple Example")
    print("=" * 60)
    print()

    video_path = pipeline.generate_video(
        topic=topic,
        target_duration=120,  # 2 minutes
        tone="informative",
        add_intro_outro=True
    )

    print()
    print("=" * 60)
    print(f"✅ Video generated successfully!")
    print(f"📹 Location: {video_path}")
    print("=" * 60)


if __name__ == "__main__":
    main()
