from .common import base_prompt, quality_rules, teacher_role
from .deep_dive import deep_dive_prompt
from .explanation import explanation_prompt

__all__ = [
    "base_prompt",
    "deep_dive_prompt",
    "explanation_prompt",
    "quality_rules",
    "teacher_role",
]
