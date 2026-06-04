"""
Chatbot Manager for the AI Learning Assistant.
Handles Google Gemini API configuration, validation, prompt construction, and response streaming.
"""
import os
from pathlib import Path
from typing import Generator, List, Dict, Any, Union
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

DEFAULT_MODEL_NAME = "gemini-2.5-flash"

class GeminiChatbotManager:
    """Manages the connection, prompt building, and interaction with Google Gemini API."""
    
    def __init__(self, api_key: str = None):
        """
        Initializes the Gemini client.
        
        Args:
            api_key (str, optional): The Gemini API key. If not provided, it will check the env.
        """
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.model_name = (os.getenv("GEMINI_MODEL") or DEFAULT_MODEL_NAME).strip()
        self.client = None
        self.is_valid = False
        self.last_error = ""
        
        if self.api_key:
            self.set_api_key(self.api_key)
                
    def set_api_key(self, api_key: str) -> bool:
        """
        Sets a new API key and reconfigures the client.
        
        Args:
            api_key (str): The new API key.
            
        Returns:
            bool: True if key was set and configured, False otherwise.
        """
        api_key = (api_key or "").strip()
        if not api_key:
            self.api_key = None
            self.client = None
            self.is_valid = False
            return False

        try:
            self.client = genai.Client(api_key=api_key)
            self.api_key = api_key
            self.is_valid = False
            self.last_error = ""
            return True
        except Exception as e:
            print(f"Error configuring Gemini with new key: {e}")
            self.last_error = str(e)
            self.client = None
            self.is_valid = False
            return False
            
    def validate_api_key(self) -> bool:
        """
        Validates the configured API key by making a minimal request to the API.
        
        Returns:
            bool: True if the key is valid and working, False otherwise.
        """
        if not self.api_key:
            self.is_valid = False
            return False

        if not self.client and not self.set_api_key(self.api_key):
            return False
            
        try:
            # Consume at least one model from the pager so the SDK performs the request.
            next(iter(self.client.models.list()), None)
            self.is_valid = True
            self.last_error = ""
            return True
        except Exception as e:
            print(f"Gemini API Key validation failed: {e}")
            self.last_error = str(e)
            self.is_valid = False
            return False

    def build_system_instruction(self, level: str, mode: str, pdf_context: str = None) -> str:
        """
        Builds the dynamic system instruction prompt based on level, mode, and PDF context.
        """
        from utils import BASE_SYSTEM_INSTRUCTION, LEVEL_PROMPTS, MODE_PROMPTS
        
        instruction = BASE_SYSTEM_INSTRUCTION
        
        # Add Learning Level Specific Guidelines
        level_prompt = LEVEL_PROMPTS.get(level, LEVEL_PROMPTS["Intermediate"])
        instruction += f"\n{level_prompt}"
        
        # Add Mode Specific Guidelines
        mode_prompt = MODE_PROMPTS.get(mode, MODE_PROMPTS["General Study"])
        instruction += f"\n{mode_prompt}"
        
        # Add PDF Context if available
        if pdf_context and pdf_context.strip():
            instruction += f"\n\n[PRIMARY CONTEXT DOCUMENT]:\n"
            instruction += "You must treat the following text extracted from the student's uploaded PDF notes as the absolute source of truth. "
            instruction += "Prioritize details in this document over general training knowledge when answering questions related to it:\n"
            instruction += "--- PDF CONTENT START ---\n"
            instruction += pdf_context
            instruction += "\n--- PDF CONTENT END ---\n"
            instruction += "\nIf the student asks a question unrelated to this context, answer normally but remind them that it's outside the PDF scope.\n"
            
        return instruction

    def normalize_history(self, history: List[Union[List[str], Dict[str, str]]]) -> List[types.Content]:
        """
        Normalizes various Gradio chat history structures to the Gemini API format.
        Gemini expects Content objects with roles of user or model.
        """
        gemini_messages = []
        for item in history:
            # Handling list/tuple format: [user_msg, bot_msg]
            if isinstance(item, (list, tuple)) and len(item) == 2:
                user_msg, model_msg = item
                if user_msg:
                    gemini_messages.append(
                        types.Content(role="user", parts=[types.Part(text=str(user_msg))])
                    )
                if model_msg:
                    gemini_messages.append(
                        types.Content(role="model", parts=[types.Part(text=str(model_msg))])
                    )
            # Handling dictionary format (Gradio 6 standard): {"role": "user"|"assistant", "content": "..."}
            elif isinstance(item, dict):
                role = item.get("role")
                content = item.get("content", "")
                if content:
                    # Convert 'assistant' or 'bot' to 'model' for Gemini
                    gemini_role = "user" if role == "user" else "model"
                    gemini_messages.append(
                        types.Content(role=gemini_role, parts=[types.Part(text=str(content))])
                    )
                    
        return gemini_messages

    def generate_response_stream(
        self,
        user_message: str,
        history: List[Any],
        level: str,
        mode: str,
        pdf_context: str = None
    ) -> Generator[str, None, None]:
        """
        Generates a streaming response from Gemini for the current message and history.
        
        Yields:
            str: Accumulating response string.
        """
        if not self.api_key:
            yield "**API Key Error**: No Gemini API key found. Please add it to your `.env` file or enter it in the interface."
            return

        if not self.client and not self.set_api_key(self.api_key):
            yield "**API Connection Error**: Could not configure the Gemini client with the provided API key."
            return
                
        try:
            # 1. Build dynamic system prompt
            system_instruction = self.build_system_instruction(level, mode, pdf_context)
            
            # 2. Normalize history and append current message
            formatted_contents = self.normalize_history(history)
            formatted_contents.append(
                types.Content(role="user", parts=[types.Part(text=str(user_message))])
            )
            
            # 3. Generate content with streaming enabled
            response = self.client.models.generate_content_stream(
                model=self.model_name,
                contents=formatted_contents,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                    max_output_tokens=2048,
                )
            )
            
            # 4. Yield chunks as they arrive
            accumulated_text = ""
            for chunk in response:
                try:
                    # Safely extract text from the chunk
                    if chunk.text:
                        accumulated_text += chunk.text
                        self.is_valid = True
                        yield accumulated_text
                except Exception as chunk_err:
                    # Safety block or generation block exception
                    if "block" in str(chunk_err).lower():
                        yield accumulated_text + "\n\n*[Response partially blocked by safety filters]*"
                        return
                    # Fallback for other issues during streaming chunk access
                    pass

            if not accumulated_text:
                yield "The model returned an empty response. Try rephrasing your question or reducing the uploaded PDF context."
                    
        except Exception as e:
            self.last_error = str(e)
            self.is_valid = False
            yield f"**Error generating response**: {str(e)}\n\nPlease ensure your API key has access to `{self.model_name}`."
