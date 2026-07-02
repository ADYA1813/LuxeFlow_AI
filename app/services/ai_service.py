"""
LuxeFlow AI
AI Content Generator
"""

from openai import OpenAI
import os


class AIService:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate_metadata(self, topic, audience, tone):

        prompt = f"""
Generate YouTube metadata.

Topic: {topic}
Audience: {audience}
Tone: {tone}

Return:

Title:
Description:
Hashtags:
"""

        response = self.client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content