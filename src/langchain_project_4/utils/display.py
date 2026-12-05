from ..models import DeepDive, Explanation


def _print_section(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(title)
    print("=" * 60)


def display_result(
    explanation: Explanation,
    deep_dive: DeepDive,
) -> None:
    """Print the composed explanation and technical deep-dive output."""
    _print_section(f"TOPIC: {explanation.topic}")

    print("\n[DEFINITION]")
    print(explanation.definition)

    print("\n[PROBLEM IT SOLVES / NECESSITY]")
    print(explanation.problem_it_solves)

    print("\n[EXPLANATION]")
    print(explanation.explanation)

    print("\n[ANALOGY]")
    print(explanation.analogy)

    print("\n[PRACTICAL EXAMPLE]")
    print(explanation.example)

    _print_section("INTERNAL WORKING")
    print(deep_dive.internal_working.overview)

    print("\nKey Components:")
    for component in deep_dive.internal_working.key_components:
        print(f"  - {component}")

    print("\nStep-by-Step Flow:")
    for index, step in enumerate(deep_dive.internal_working.steps, start=1):
        print(f"  {index}. {step}")

    _print_section("PROS & CONS")
    print("Pros:")
    for pro in deep_dive.pros:
        print(f"  + {pro}")

    print("\nCons / Trade-offs:")
    for con in deep_dive.cons:
        print(f"  - {con}")

    _print_section("INDUSTRY APPLICATIONS")
    for index, app in enumerate(deep_dive.industry_applications, start=1):
        print(f"\n{index}. {app.sector_or_system}")
        print(f"   Use Case: {app.use_case}")
        print(f"   Impact:   {app.impact}")
