from schemas.models import GeneratorOutput, ReviewerOutput

class ReviewerAgent:
    def review(self, gen_output: GeneratorOutput) -> ReviewerOutput:
        feedback = []

        # Check if explanation is empty
        if not gen_output.explanation.strip():
            feedback.append("The 'Grade explanation' is empty")

        # Check if MCQs exist
        if not gen_output.mcqs:
            feedback.append("The 'mcqs' field is empty")

        # Check MCQs content correctness (basic example)
        for idx, mcq in enumerate(gen_output.mcqs):
            if len(mcq.options) != 4:
                feedback.append(f"Question {idx+1} does not have 4 options")

        status = "pass" if not feedback else "fail"
        return ReviewerOutput(status=status, feedback=feedback)
