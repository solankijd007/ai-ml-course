"""AI/ML Course - Day 8 Mini Project 08: Multi-Provider LLM Client Simulator.

Demonstrates Base class, Inheritance, super().__init__, Method Overriding,
and polymorphism (calling the same .generate() interface on different clients).
"""


class BaseLLMClient:
    """Base class for all LLM API providers."""

    def __init__(self, model_name: str, temperature: float = 0.2) -> None:
        self.model_name = model_name
        self.temperature = temperature
        self.total_requests = 0

    def generate(self, prompt: str) -> str:
        self.total_requests += 1
        return f"[{self.model_name}] Generic response for: {prompt}"

    def __str__(self) -> str:
        return f"{self.__class__.__name__}(model={self.model_name}, requests={self.total_requests})"


class OpenAIClient(BaseLLMClient):
    """Simulated OpenAI client inheriting from BaseLLMClient."""

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.2, org: str = "default") -> None:
        super().__init__(model_name, temperature)
        self.org = org

    def generate(self, prompt: str) -> str:
        self.total_requests += 1
        return f"[OpenAI | {self.model_name} | temp={self.temperature}] Answer -> {prompt}"


class GeminiClient(BaseLLMClient):
    """Simulated Gemini client inheriting from BaseLLMClient."""

    def __init__(self, model_name: str = "gemini-2.5-flash", temperature: float = 0.3, safety_mode: str = "standard") -> None:
        super().__init__(model_name, temperature)
        self.safety_mode = safety_mode

    def generate(self, prompt: str) -> str:
        self.total_requests += 1
        return f"[Gemini | {self.model_name} | safety={self.safety_mode}] Answer -> {prompt}"


def main() -> None:
    clients: list[BaseLLMClient] = [
        OpenAIClient("gpt-4o-mini", temperature=0.1),
        GeminiClient("gemini-2.5-flash", temperature=0.5, safety_mode="strict"),
    ]

    prompts = [
        "Explain Python OOP in 1 sentence.",
        "What is RAG?",
    ]

    print("===== Multi-Provider LLM Simulator =====")
    for client in clients:
        for p in prompts:
            print(client.generate(p))
        print("Status:", client)
        print("-" * 50)


if __name__ == "__main__":
    main()
