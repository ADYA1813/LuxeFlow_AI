"""
LuxeFlow AI
AI Service — Gemini with an elegant local atelier fallback
"""

from __future__ import annotations

import json
import re
from typing import Any

from app.ai.gemini_client import GeminiClient
from app.ai.prompt_builder import PromptBuilder
from app.logger.logger import logger


def _clean_json(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:json)?", "", text).strip()
    text = re.sub(r"```$", "", text).strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)
    return match.group(0) if match else text


def _local_metadata(topic: str, audience: str, tone: str) -> dict[str, Any]:
    audience_bit = f" for {audience}" if audience else ""
    tone_word = (tone or "cinematic").lower()
    title = f"{topic}: The {tone_word.title()} Briefing{audience_bit}"
    if len(title) > 70:
        title = f"{topic} — {tone_word.title()} Cut"
    description = (
        f"{topic} deserves more than a rough draft.\n\n"
        f"This {tone_word} briefing{audience_bit} unpacks the idea with clarity, "
        "rhythm, and a finish built for YouTube — hook, insight, and a reason to stay.\n\n"
        "Subscribe to LuxeFlow AI for studio-grade automation: scripts, voices, "
        "and publishing in one atelier.\n\n"
        f"#LuxeFlow #{topic.replace(' ', '')}"
    )
    slug = re.sub(r"[^a-z0-9]+", "", topic.lower())[:18] or "creator"
    hashtags = (
        f"#{slug} #LuxeFlowAI #YouTubeSEO #Voiceover #ContentStudio "
        f"#CreatorEconomy #{tone_word.replace(' ', '')} #ShortForm #Automation "
        "#AINarration #PodcastGrowth #VideoMarketing #AudioBrand #PublishReady #StudioFlow"
    )
    return {
        "title": title[:70],
        "description": description,
        "hashtags": hashtags,
        "tags": f"{topic}, {tone_word}, youtube, voiceover, luxeflow",
        "hook": f"What if {topic.lower()} was produced like a luxury house?",
        "provider": "atelier",
    }


def _local_script(topic: str, audience: str, tone: str, duration: str) -> dict[str, Any]:
    who = audience or "people who care about craft"
    voice = (tone or "cinematic").lower()
    script = (
        f"Stop scrolling. {topic} is about to sound expensive.\n\n"
        f"[pause]\n\n"
        f"Most {who} are drowning in drafts that never ship. "
        f"Today we cut through the noise with a {voice} take on {topic} — "
        "clean, paced, and built to be heard.\n\n"
        "Here is the shift: automation is not the opposite of taste. "
        "It is how taste scales. Script. Voice. Queue. Publish. "
        "That is the LuxeFlow.\n\n"
        "[pause]\n\n"
        f"If {topic.lower()} matters to you, stay until the last line. "
        "Then generate the next one. Hit follow, drop this in your pipeline, "
        "and let the studio run while you create."
    )
    return {
        "title": f"{topic} — {voice.title()} Voice Memo",
        "script": script,
        "hook": f"Stop scrolling. {topic} is about to sound expensive.",
        "cta": "Generate the next one inside LuxeFlow AI.",
        "chapters": ["hook", "insight", "shift", "cta"],
        "duration": duration,
        "provider": "atelier",
    }


class AIService:
    def __init__(self):
        self.provider = GeminiClient()

    def _parse(self, raw: str, fallback: dict) -> dict:
        try:
            data = json.loads(_clean_json(raw))
            if isinstance(data, dict):
                merged = dict(fallback)
                merged.update({k: v for k, v in data.items() if v is not None})
                merged["provider"] = "gemini"
                return merged
        except Exception as exc:
            logger.warning("AI JSON parse failed: %s", exc)
        fallback = dict(fallback)
        fallback["description"] = raw
        fallback["provider"] = "gemini-raw"
        return fallback

    def generate_video_metadata(
        self,
        topic: str,
        audience: str = "",
        tone: str = "",
    ) -> dict:
        local = _local_metadata(topic, audience, tone)
        if not topic.strip():
            raise ValueError("Topic is required.")
        if not self.provider.available:
            logger.info("Using atelier metadata for '%s'", topic)
            return local
        try:
            prompt = PromptBuilder.build(topic, audience, tone)
            response = self.provider.generate_content(prompt)
            return self._parse(response["raw"], local)
        except Exception as exc:
            logger.warning("Gemini metadata failed, using atelier: %s", exc)
            local["warning"] = str(exc)
            return local

    def generate_script(
        self,
        topic: str,
        audience: str = "",
        tone: str = "",
        duration: str = "60s",
    ) -> dict:
        local = _local_script(topic, audience, tone, duration)
        if not topic.strip():
            raise ValueError("Topic is required.")
        if not self.provider.available:
            return local
        try:
            prompt = PromptBuilder.script(topic, audience, tone, duration)
            response = self.provider.generate_content(prompt)
            return self._parse(response["raw"], local)
        except Exception as exc:
            logger.warning("Gemini script failed, using atelier: %s", exc)
            local["warning"] = str(exc)
            return local
