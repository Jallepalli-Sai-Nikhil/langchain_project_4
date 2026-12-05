from langchain_core.runnables import (
    RunnableLambda,
    RunnablePassthrough,
)

from ..models import Explanation

from .deep_dive import deep_dive_chain
from .explanation import explanation_chain


def prepare_deep_dive_input(
    explanation: Explanation,
) -> dict[str, str]:
    """Serialize stage-1 explanation output as input for stage-2 deep dive."""
    return {
        "topic": explanation.topic,
        "explanation": explanation.model_dump_json(),
    }


pipeline = explanation_chain | {
    "explanation": RunnablePassthrough(),
    "deep_dive": (
        RunnableLambda(prepare_deep_dive_input)
        | deep_dive_chain
    ),
}
