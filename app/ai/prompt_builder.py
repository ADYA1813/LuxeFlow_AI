"""
LuxeFlow AI
Prompt Builder
"""

from __future__ import annotations


class PromptBuilder:
    @staticmethod
    def build(topic: str, audience: str, tone: str) -> str:
        return f"""
You are a luxury YouTube content director and SEO strategist.

Create a high-converting metadata package.

Topic: {topic}
Audience: {audience or "curious modern viewers"}
Tone: {tone or "Professional"}

Return ONLY valid JSON with this shape:
{{
  "title": "a magnetic title under 70 characters",
  "description": "a 2-3 paragraph YouTube description with a hook, value, and CTA",
  "hashtags": "15 relevant hashtags separated by spaces",
  "tags": "comma separated tags",
  "hook": "the first spoken sentence"
}}
""".strip()

    @staticmethod
    def script(topic: str, audience: str, tone: str, duration: str = "60s") -> str:
        return f"""
You are an elite audio showrunner for LuxeFlow AI.

Write a spoken-word script designed to be read aloud.

Topic: {topic}
Audience: {audience or "ambitious creators"}
Tone: {tone or "Cinematic"}
Target length: {duration}

Rules:
- Write words meant for the ear, not the page.
- Open with a hook in the first 8 words.
- Use short sentences and natural pauses.
- End with a clear call to action.
- Do not include stage directions except [pause] where needed.

Return ONLY valid JSON:
{{
  "title": "...",
  "script": "full spoken script",
  "hook": "...",
  "cta": "...",
  "chapters": ["hook", "insight", "proof", "cta"],
  "duration": "{duration}"
}}
""".strip()
