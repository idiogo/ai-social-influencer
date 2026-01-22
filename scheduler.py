"""Scheduler for automated video generation."""

import schedule
import time
from datetime import datetime
from pathlib import Path

from config.settings import settings
from src.pipeline import VideoPipeline


class VideoScheduler:
    """Scheduler for automated video generation."""

    def __init__(self, topics_file: Path = None):
        """Initialize the scheduler.

        Args:
            topics_file: Path to file with topics (one per line)
        """
        self.pipeline = VideoPipeline()
        self.topics_file = topics_file
        self.topics = self._load_topics()
        self.current_topic_index = 0

    def _load_topics(self):
        """Load topics from file or use defaults."""
        if self.topics_file and self.topics_file.exists():
            with open(self.topics_file, 'r', encoding='utf-8') as f:
                return [line.strip() for line in f if line.strip()]

        # Default topics if no file provided
        return [
            "Como a Inteligência Artificial está transformando o mercado de trabalho",
            "5 Tendências Tecnológicas que vão dominar 2024",
            "Energia Solar: Vale a pena investir?",
            "Como começar a investir com pouco dinheiro",
            "Produtividade: Técnicas comprovadas pela ciência",
        ]

    def generate_next_video(self):
        """Generate the next video from the topics list."""
        if not self.topics:
            print("❌ No topics available")
            return

        topic = self.topics[self.current_topic_index]
        self.current_topic_index = (self.current_topic_index + 1) % len(self.topics)

        print(f"\n{'='*60}")
        print(f"⏰ Scheduled Job - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"📝 Topic: {topic}")
        print(f"{'='*60}\n")

        try:
            video_path = self.pipeline.generate_video(
                topic=topic,
                target_duration=settings.max_video_length,
                tone="informative"
            )
            print(f"\n✅ Scheduled video generated: {video_path}")
        except Exception as e:
            print(f"\n❌ Error generating video: {e}")

    def start(self):
        """Start the scheduler."""
        if not settings.enable_scheduling:
            print("⚠️  Scheduling is disabled in settings")
            print("   Set ENABLE_SCHEDULING=true in .env to enable")
            return

        schedule_time = settings.schedule_time
        print(f"🤖 AI Social Influencer Scheduler Started")
        print(f"⏰ Schedule: Daily at {schedule_time}")
        print(f"📝 Topics loaded: {len(self.topics)}")
        print(f"🌍 Timezone: {settings.schedule_timezone}")
        print(f"{'='*60}\n")

        # Schedule the job
        schedule.every().day.at(schedule_time).do(self.generate_next_video)

        # Optional: Run immediately on start (for testing)
        # self.generate_next_video()

        print("⏳ Waiting for scheduled time...")
        print("   Press Ctrl+C to stop\n")

        # Run scheduler
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
        except KeyboardInterrupt:
            print("\n\n👋 Scheduler stopped by user")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='AI Social Influencer Scheduler')
    parser.add_argument(
        '--topics',
        type=Path,
        help='Path to topics file (one topic per line)'
    )
    parser.add_argument(
        '--run-now',
        action='store_true',
        help='Run immediately instead of scheduling'
    )

    args = parser.parse_args()

    scheduler = VideoScheduler(topics_file=args.topics)

    if args.run_now:
        print("▶️  Running immediately (not scheduling)")
        scheduler.generate_next_video()
    else:
        scheduler.start()


if __name__ == "__main__":
    main()
