"""
Training Data Curation Bot
Enterprise - grade training data curation bot for LLM fine - tuning
using Decodo + Python automation .
"""

__version__="0.1.0"
__author__="varun"
__description__="training data curation bot for the lllm fune tunning"

from .core.config import settings
from .core.logging import get_logger
from .core.exceptions import TrainingDataBotError

from .bot import TrainingDataBot

from .sources import (
    PDFLoader,
    WebLoader,
    DocumentLoader,
    UnifiedLoader,
)

from .tasks import (
    QAGenerator,
    ClassificationGenerator,
    SummarizationGenerator,
    TaskTemplate,  
)

from .decodo import Decodoclient
from .preprocessing import TextPreprocessor
from .evaluation import QualityEvaluator

from .utils import DatasetExporter

__all__ = [
    "TrainingDataBot",
    "settings",
    "get_logger",
    "TrainingDataBotError",
    "PDFLoader",
    "WebLoader",
    "DocumentLoader",
    "UnifiedLoader",
    "QAGenerator",
    "ClassificationGenerator",
    "SummarizationGenerator",
    "TaskTemplate",
    "DecodoClient",
    "TextPreprocessor",
    "QualityEvaluator",
    "DatasetExporter",
]
