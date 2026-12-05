from pydantic import BaseModel, Field


class InternalWorking(BaseModel):
    """Under-the-hood mechanics and execution flow of a technical concept."""

    overview: str = Field(
        description="How the concept works internally at an architectural or systems level"
    )
    key_components: list[str] = Field(
        description="Core components, data structures, or mechanisms involved"
    )
    steps: list[str] = Field(
        description="Ordered step-by-step internal execution or lifecycle flow"
    )


class IndustryApplication(BaseModel):
    """Real-world production usage in industry."""

    sector_or_system: str = Field(
        description="Industry domain, system category, or notable real-world adoption example"
    )
    use_case: str = Field(
        description="How the concept is used in production"
    )
    impact: str = Field(
        description="Concrete engineering or business benefit gained"
    )


class DeepDive(BaseModel):
    """Detailed technical analysis covering internals, trade-offs, and industry adoption."""

    internal_working: InternalWorking = Field(
        description="Detailed breakdown of internal mechanics and flow"
    )
    pros: list[str] = Field(
        description="Key advantages and strengths"
    )
    cons: list[str] = Field(
        description="Limitations, trade-offs, failure modes, and cases where it should be avoided"
    )
    industry_applications: list[IndustryApplication] = Field(
        description="Real-world industry use cases and production patterns"
    )
