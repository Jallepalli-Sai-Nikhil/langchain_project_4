from textwrap import dedent

from langchain_core.prompts import ChatPromptTemplate

from .common import base_prompt


deep_dive_task_prompt = ChatPromptTemplate.from_messages([
    (
        "human",
        dedent(
            """
            Based on this foundational explanation of "{topic}":

            {explanation}

            Provide a deep technical analysis covering:
            1. Internal working: architectural overview, key components, and ordered step-by-step execution flow.
            2. Pros: concrete advantages and strengths.
            3. Cons: limitations, operational trade-offs, and when not to use it.
            4. Industry applications: real-world production use cases, systems/sectors adopting it, and practical impact.
            """
        ).strip(),
    )
])


deep_dive_prompt = (
    base_prompt + deep_dive_task_prompt
).partial(
    audience="software engineer"
)
