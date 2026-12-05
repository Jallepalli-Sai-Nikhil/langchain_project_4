from ..llm import llm
from ..models import Explanation
from ..prompts import explanation_prompt


structured_llm = llm.with_structured_output(
    Explanation
)


explanation_chain = explanation_prompt | structured_llm