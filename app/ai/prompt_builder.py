"""
LuxeFlow AI
Prompt Builder
"""


class PromptBuilder:
    """
    Builds prompts for Gemini AI.
    """

    @staticmethod
    def build_video_prompt(
        topic: str,
        audience: str = "",
        tone: str = ""
    ) -> str:

        return f"""
You are an expert YouTube SEO strategist.

Generate professional YouTube content.

Requirements:

1. Create ONE catchy YouTube title.
2. Create an SEO optimized description.
3. Generate exactly 15 hashtags.

Topic:
{topic}

Audience:
{audience}

Tone:
{tone}

Return ONLY in this format:

TITLE:
...

DESCRIPTION:
...

HASHTAGS:
...
"""