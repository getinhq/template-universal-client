# pyrefly: ignore [missing-import]
import litellm

class UniversalLLM:
    def generate(self, model: str, prompt: str) -> dict:
        """
        Uses litellm.completion to get a response for the given prompt.
        Normalizes the return value into the following strict dictionary format:
        {
            "content": "The actual text response from the model",
            "usage": {
                "prompt_tokens": int,
                "completion_tokens": int,
                "total_tokens": int
            },
            "model": str
        }
        """
        # TODO: Call litellm.completion and parse the result into the dict structure above
        pass
