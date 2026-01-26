from schemas.models import GeneratorInput
from agents.generator_agent import GeneratorAgent
from agents.reviewer_agent import ReviewerAgent

class AgentPipeline:
    def __init__(self, generator: GeneratorAgent, reviewer: ReviewerAgent):
        self.generator = generator
        self.reviewer = reviewer

    def run(self, input_data: GeneratorInput):
        # 1️⃣ Generate
        gen_output = self.generator.generate(input_data)

        # 2️⃣ Review
        review = self.reviewer.review(gen_output)

        # 3️⃣ Refine if fail
        refined_output = None
        if review.status == "fail":
            input_data.feedback = review.feedback
            refined_output = self.generator.generate(input_data)

        return {
            "generator_output": gen_output.dict(),
            "reviewer_output": review.dict(),
            "refined_output": refined_output.dict() if refined_output else None
        }
