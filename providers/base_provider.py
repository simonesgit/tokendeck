from abc import ABC, abstractmethod
from typing import Dict, List, Any, Optional


class BaseProvider(ABC):
    @abstractmethod
    def get_enabled_models(self) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_model_usage(self, model_id: str) -> Optional[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_available_models(self) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass
