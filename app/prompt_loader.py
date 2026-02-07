from pathlib import Path

BASE_PATH=Path(__file__).parent / "prompts"

"""
    1. Path(__file__) => /home/ucodesoft/python/ai-chatbot/app/prompt_loader.py
    2. Path(__file__).parent => /home/ucodesoft/python/ai-chatbot/app
    3. file_path.read_text() => get all the content in string
"""

def load_prompt(prompt_type: str,version: str) -> str:
    """
        prompt_type: 'system' or 'developer'
        version: v1
    """
    file_path = BASE_PATH/prompt_type/f"{version}.txt"
    return file_path.read_text()

#Now it is completed with study  