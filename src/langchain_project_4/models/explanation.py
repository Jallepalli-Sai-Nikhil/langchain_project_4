from pydantic import BaseModel, Field


class Explanation(BaseModel):
    """Core conceptual explanation and problem context for a technical topic."""

    topic: str = Field(
        description="Name of the technical concept"
    )
    definition: str = Field(
        description="Accurate, concise technical definition"
    )
    problem_it_solves: str = Field(
        description="The concrete problem, bottleneck, or limitation this concept solves and why it became necessary"
    )
    explanation: str = Field(
        description="Clear, structured explanation building from fundamentals"
    )
    analogy: str = Field(
        description="Intuitive real-world analogy"
    )
    example: str = Field(
        description="Practical software engineering example"
    )
