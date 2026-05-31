from abc import ABC, abstractmethod
from typing import Any
from backend.orchestrator.state import PipelineState

class BaseAgent(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        ...

    @abstractmethod
    def execute(self, state: PipelineState) -> PipelineState:
        ...

    def validate_inputs(self, state: PipelineState) -> None:
        pass
