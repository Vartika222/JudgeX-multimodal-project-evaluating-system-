import os
import google.generativeai as genai
from typing import Dict, Any, Optional
import json
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def run_gemini(prompt: str, model_name: str = "models/gemini-2.5-flash", temperature: float = 0.7) -> Dict[str, Any]:
    """
    Run a prompt through the Gemini API and return the response.
    
    Args:
        prompt: The prompt to send to the model
        model_name: The name of the Gemini model to use (e.g., 'gemini-pro')
        temperature: Controls randomness in the response (0.0 to 1.0)
        
    Returns:
        Dictionary containing the model's response or error
    """
    try:
        # Configure the Gemini API with the API key from environment variables
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        
        # Create the model with safety settings
        generation_config = {
            "temperature": temperature,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 2048,
        }
        
        model = genai.GenerativeModel(
            model_name=model_name,
            generation_config=generation_config,
            safety_settings=[
                {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
                {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
            ]
        )
        
        # Generate content
        response = model.generate_content(prompt)
        
        # Return the response text
        if hasattr(response, 'text'):
            return {"text": response.text}
        elif hasattr(response, 'parts'):
            return {"text": " ".join(part.text for part in response.parts if hasattr(part, 'text'))}
        else:
            return {"error": "Unexpected response format from Gemini API"}
        
    except Exception as e:
        return {"error": str(e)}
