from .base_provider import BaseProvider
from .volcano_engine import VolcanoEngineProvider

__all__ = ['BaseProvider', 'VolcanoEngineProvider']

PROVIDER_REGISTRY = {
    'volcano_engine': VolcanoEngineProvider
}
