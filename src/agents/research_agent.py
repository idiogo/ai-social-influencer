"""Research agent for topic research and script generation."""

import json
from typing import Optional
from anthropic import Anthropic
from openai import OpenAI

from config.settings import settings
from src.models.content import Script, ScriptSegment, GraphicSpec


class ResearchAgent:
    """Agent responsible for researching topics and generating video scripts."""

    def __init__(self, provider: Optional[str] = None):
        """Initialize the research agent.

        Args:
            provider: LLM provider to use (anthropic or openai). Defaults to settings.
        """
        self.provider = provider or settings.llm_provider

        if self.provider == "anthropic":
            self.client = Anthropic(api_key=settings.anthropic_api_key)
            self.model = "claude-3-5-sonnet-20241022"
        elif self.provider == "openai":
            self.client = OpenAI(api_key=settings.openai_api_key)
            self.model = "gpt-4-turbo-preview"
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def research_and_create_script(
        self,
        topic: str,
        target_duration: int = 120,
        tone: str = "informative",
        include_graphics: bool = True
    ) -> Script:
        """Research a topic and create a complete video script.

        Args:
            topic: The topic to research and create content about
            target_duration: Target video duration in seconds
            tone: Tone of the video (informative, casual, professional, etc.)
            include_graphics: Whether to include graphic specifications

        Returns:
            Complete Script object with segments and graphics
        """
        prompt = self._build_research_prompt(topic, target_duration, tone, include_graphics)

        if self.provider == "anthropic":
            response = self._call_anthropic(prompt)
        else:
            response = self._call_openai(prompt)

        return self._parse_script_response(response, topic, tone)

    def _build_research_prompt(
        self,
        topic: str,
        target_duration: int,
        tone: str,
        include_graphics: bool
    ) -> str:
        """Build the prompt for script generation."""
        graphics_instruction = ""
        if include_graphics:
            graphics_instruction = """
For each segment where data visualization would be helpful, include a graphic specification with:
- type: chart type (bar, line, pie, scatter, etc.)
- title: chart title
- data: sample data structure
- timestamp: when to show it (in seconds from start)
- duration: how long to show it
"""

        return f"""You are a professional content researcher and scriptwriter for a social media influencer channel.

Topic: {topic}
Target Duration: {target_duration} seconds
Tone: {tone}

Your task:
1. Research the topic thoroughly
2. Create an engaging, informative video script
3. Break the script into clear segments (introduction, main points, conclusion)
4. Suggest relevant data visualizations and graphics where appropriate
{graphics_instruction}

Output your response as a JSON object with this structure:
{{
    "title": "Engaging video title",
    "description": "SEO-optimized description",
    "tags": ["tag1", "tag2", "tag3"],
    "target_audience": "Description of target audience",
    "segments": [
        {{
            "text": "Script text for this segment",
            "duration": estimated_seconds,
            "graphics": [
                {{
                    "type": "bar",
                    "title": "Chart title",
                    "data": {{"labels": ["A", "B"], "values": [10, 20]}},
                    "timestamp": 15.0,
                    "duration": 5.0
                }}
            ],
            "notes": "Optional production notes"
        }}
    ]
}}

Focus on creating engaging, accurate content that educates and entertains the audience.
Make sure the script flows naturally and includes hooks to keep viewers watching."""

    def _call_anthropic(self, prompt: str) -> str:
        """Call Anthropic API."""
        message = self.client.messages.create(
            model=self.model,
            max_tokens=4000,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text

    def _call_openai(self, prompt: str) -> str:
        """Call OpenAI API."""
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return response.choices[0].message.content

    def _parse_script_response(self, response: str, topic: str, tone: str) -> Script:
        """Parse the LLM response into a Script object."""
        # Extract JSON from response if wrapped in markdown code blocks
        response = response.strip()
        if response.startswith("```json"):
            response = response[7:]
        if response.startswith("```"):
            response = response[3:]
        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        data = json.loads(response)

        # Parse segments
        segments = []
        for seg_data in data.get("segments", []):
            graphics = []
            for graphic_data in seg_data.get("graphics", []):
                graphics.append(GraphicSpec(**graphic_data))

            segments.append(ScriptSegment(
                text=seg_data["text"],
                duration=seg_data.get("duration"),
                graphics=graphics,
                notes=seg_data.get("notes")
            ))

        # Calculate estimated duration
        estimated_duration = sum(
            seg.duration for seg in segments if seg.duration
        ) or None

        return Script(
            topic=topic,
            title=data["title"],
            description=data["description"],
            tags=data.get("tags", []),
            segments=segments,
            estimated_duration=estimated_duration,
            target_audience=data.get("target_audience"),
            tone=tone
        )
