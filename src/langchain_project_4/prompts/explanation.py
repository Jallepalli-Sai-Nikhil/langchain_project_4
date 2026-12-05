from textwrap import dedent

from langchain_core.prompts import ChatPromptTemplate

from .common import base_prompt


explanation_task_prompt = ChatPromptTemplate.from_messages([
    (
        "human",
        dedent(
            """
            Analyze and explain the following technical concept:

            {question}

            Provide:
            1. Topic name.
            2. Accurate technical definition.
            3. What problem it solves and why it is necessary.
            4. Clear explanation from first principles.
            5. Real-world analogy.
            6. Practical software engineering example.
            """
        ).strip(),
    )
])


explanation_prompt = (
    base_prompt + explanation_task_prompt
).partial(
    audience="software engineer"
)
