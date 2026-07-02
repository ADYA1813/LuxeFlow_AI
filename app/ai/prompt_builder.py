"""
LuxeFlow AI
Prompt Builder
"""


class PromptBuilder:

    @staticmethod
    def build(topic: str, audience: str, tone: str) -> str:

        return f"""
You are a professional YouTube SEO expert.

Generate a YouTube package.

Topic:
{topic}

Audience:
{audience}

Tone:
{tone}

Return ONLY valid JSON.

Example:

{{
"title":"...",
"description":"...",
"hashtags":"..."
}}
"""