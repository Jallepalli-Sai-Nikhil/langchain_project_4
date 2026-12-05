from ..llm import llm
from ..models import DeepDive
from ..prompts import deep_dive_prompt


structured_llm = llm.with_structured_output(
    DeepDive
)


deep_dive_chain = deep_dive_prompt | structured_llm
