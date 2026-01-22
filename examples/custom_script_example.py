"""Example of using custom scripts and manual control."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.models.content import Script, ScriptSegment, GraphicSpec
from src.services.voice_service import VoiceService
from src.services.avatar_service import AvatarService
from src.services.graphics_service import GraphicsService
from src.services.video_service import VideoService


def main():
    """Generate a video with a custom script."""

    # Create a custom script manually
    script = Script(
        topic="Python Tips",
        title="5 Dicas Essenciais de Python para Iniciantes",
        description="Aprenda 5 dicas fundamentais para melhorar seu código Python hoje mesmo!",
        tags=["python", "programação", "tutorial", "dicas"],
        segments=[
            ScriptSegment(
                text="Olá! Hoje vou compartilhar 5 dicas essenciais de Python que todo iniciante precisa conhecer.",
                duration=5.0
            ),
            ScriptSegment(
                text="Primeira dica: use list comprehensions para código mais limpo e eficiente.",
                duration=8.0,
                graphics=[
                    GraphicSpec(
                        type="bar",
                        title="Performance: Loop vs List Comprehension",
                        data={
                            "labels": ["Loop tradicional", "List Comprehension"],
                            "values": [100, 65],
                            "y_label": "Tempo (ms)"
                        },
                        timestamp=10.0,
                        duration=5.0
                    )
                ]
            ),
            ScriptSegment(
                text="Segunda dica: aproveite o poder dos context managers com 'with' para gerenciar recursos.",
                duration=8.0
            ),
            ScriptSegment(
                text="E lembre-se: código Python deve ser legível e explícito. Obrigado por assistir!",
                duration=5.0
            )
        ],
        tone="casual"
    )

    print("🎬 Generating video from custom script...")

    # Initialize services
    voice_service = VoiceService()
    avatar_service = AvatarService()
    graphics_service = GraphicsService()
    video_service = VideoService()

    # Generate audio
    print("🎤 Generating audio...")
    audio_path = voice_service.generate_audio(
        text=script.get_full_text(),
        output_filename="custom_audio.mp3"
    )

    # Generate graphics
    print("📊 Generating graphics...")
    graphic_paths = []
    for segment in script.segments:
        for graphic in segment.graphics:
            path = graphics_service.generate_graphic(graphic, f"custom_graphic_{graphic.type}.png")
            graphic_paths.append((path, graphic.timestamp, graphic.duration))

    # Generate avatar video
    print("🎭 Generating avatar video...")
    avatar_path = avatar_service.generate_avatar_video(
        audio_path=audio_path,
        output_filename="custom_avatar.mp4"
    )

    # Compose final video
    print("🎞️  Composing final video...")
    final_path = video_service.compose_final_video(
        avatar_video_path=avatar_path,
        graphics_paths=graphic_paths,
        output_filename="custom_final.mp4"
    )

    print(f"\n✅ Custom video generated: {final_path}")


if __name__ == "__main__":
    main()
