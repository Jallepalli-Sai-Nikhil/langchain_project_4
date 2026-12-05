from textwrap import dedent

from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate


teacher_role = SystemMessagePromptTemplate.from_template(
    dedent(
        """
        You are an experienced staff software engineer and technical educator.

        Your audience is a {audience}.
        Explain concepts accurately, deeply, and practically.
        """
    ).strip()
)


quality_rules = SystemMessagePromptTemplate.from_template(
    dedent(
        """
        Follow these rules:

        - Be technically accurate; never invent facts or benchmarks.
        - Explain the "why" and underlying mechanics, not just surface definitions.
        - Avoid vague buzzwords; use concrete software engineering examples.
        - Highlight real trade-offs, failure modes, and production considerations.
        """
    ).strip()
)


base_prompt = ChatPromptTemplate.from_messages([
    teacher_role,
    quality_rules,
])
