"""Voice/TTS service for generating audio from text."""

from pathlib import Path
from typing import Optional
from elevenlabs import generate, save, set_api_key
from gtts import gTTS

from config.settings import settings


class VoiceService:
    """Service for text-to-speech generation."""

    def __init__(self, provider: Optional[str] = None):
        """Initialize the voice service.

        Args:
            provider: TTS provider to use. Defaults to settings.
        """
        self.provider = provider or settings.tts_provider
        self.output_dir = settings.output_dir / "audio"

        if self.provider == "elevenlabs":
            set_api_key(settings.elevenlabs_api_key)
            self.voice_id = settings.elevenlabs_voice_id

    def generate_audio(
        self,
        text: str,
        output_filename: str,
        voice_settings: Optional[dict] = None
    ) -> Path:
        """Generate audio from text.

        Args:
            text: Text to convert to speech
            output_filename: Output filename (without path)
            voice_settings: Optional voice configuration

        Returns:
            Path to the generated audio file
        """
        output_path = self.output_dir / output_filename

        if self.provider == "elevenlabs":
            return self._generate_elevenlabs(text, output_path, voice_settings)
        elif self.provider == "google":
            return self._generate_google(text, output_path)
        else:
            raise ValueError(f"Unsupported TTS provider: {self.provider}")

    def _generate_elevenlabs(
        self,
        text: str,
        output_path: Path,
        voice_settings: Optional[dict]
    ) -> Path:
        """Generate audio using ElevenLabs."""
        audio = generate(
            text=text,
            voice=self.voice_id,
            model="eleven_multilingual_v2"
        )
        save(audio, str(output_path))
        return output_path

    def _generate_google(self, text: str, output_path: Path) -> Path:
        """Generate audio using Google TTS (gTTS)."""
        tts = gTTS(text=text, lang='pt', slow=False)
        tts.save(str(output_path))
        return output_path

    def get_audio_duration(self, audio_path: Path) -> float:
        """Get duration of an audio file in seconds.

        Args:
            audio_path: Path to audio file

        Returns:
            Duration in seconds
        """
        from moviepy.editor import AudioFileClip

        with AudioFileClip(str(audio_path)) as audio:
            return audio.duration
