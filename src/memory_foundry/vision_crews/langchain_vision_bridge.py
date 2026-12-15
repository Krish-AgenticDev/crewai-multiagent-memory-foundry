"""Direct LangChain Gemini multimodal message client for validating image prompts outside Crews."""

import os

from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI


class DirectLangChainVisionProbe:
    """Sends mixed text + image URL payloads via `ChatGoogleGenerativeAI`."""

    def __init__(self, model_name: str = "gemini-2.5-flash") -> None:
        self._vision_chat = ChatGoogleGenerativeAI(
            model=model_name,
            google_api_key=os.getenv("GEMINI_API_KEY", ""),
        )

    def describe_remote_image(self, image_url: str, prompt_text: str = "Describe key structural details in this image.") -> str:
        """Invoke multimodal Gemini directly using multipart HumanMessage blocks."""
        multimodal_turn = [
            HumanMessage(
                content=[
                    {"type": "text", "text": prompt_text},
                    {"type": "image_url", "image_url": image_url},
                ]
            )
        ]
        reply = self._vision_chat.invoke(multimodal_turn)
        return str(reply.content)
