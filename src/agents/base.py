from dataclasses import dataclass, field
from typing import Optional
from abc import ABC, abstractmethod


@dataclass
class AgentResult:
    success: bool
    content: str
    metadata: dict = field(default_factory=dict)
    token_usage: int = 0


class BaseAgent(ABC):
    """Base class for all DevFlow agents."""

    def __init__(self, model_provider: str = "claude"):
        self.model_provider = model_provider
        self.total_tokens = 0

    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @property
    @abstractmethod
    def role(self) -> str:
        ...

    @property
    @abstractmethod
    def system_prompt(self) -> str:
        ...

    @abstractmethod
    def execute(self, context: dict) -> AgentResult:
        ...

    def _simulate_token_usage(self, prompt_tokens: int, output_tokens: int) -> None:
        self.total_tokens += prompt_tokens + output_tokens
