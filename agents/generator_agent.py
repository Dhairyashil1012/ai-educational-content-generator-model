import json
from llm.openai_client import OpenAIClient
from schemas.models import GeneratorInput, GeneratorOutput

class GeneratorAgent:
    def __init__(self, llm_client: OpenAIClient):
        self.llm = llm_client

    def generate(self, input_data: GeneratorInput) -> GeneratorOutput:
        feedback_text = ""
        if input_data.feedback:
            feedback_text = "Please fix the following: " + "; ".join(input_data.feedback)

        prompt = f"""
        Generate educational content for Grade {input_data.grade} on the topic '{input_data.topic}'.
        Return a JSON strictly in this format:
        {{
            "explanation": "...", 
            "mcqs": [
                {{
                    "question": "...",
                    "options": ["A", "B", "C", "D"],
                    "answer": "B"
                }}
            ]
        }}
        {feedback_text}
        """

        raw_output = self.llm.generate(prompt)

        # Safely parse JSON
        try:
            data = json.loads(raw_output)
        except json.JSONDecodeError:
            # fallback if LLM returned invalid JSON
            data = {"explanation": "", "mcqs": []}

        return GeneratorOutput(**data)
