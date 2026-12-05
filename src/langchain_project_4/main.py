import sys

from .chains import pipeline
from .utils import display_result


def main() -> None:
    """Run the structured technical explainer CLI."""
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:]).strip()
    else:
        try:
            question = input("Ask a technical question: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nCancelled.")
            return

    if not question:
        print("Question cannot be empty.")
        return

    try:
        result = pipeline.invoke({"question": question})
    except Exception as exc:
        print(f"Error generating explanation: {exc}", file=sys.stderr)
        sys.exit(1)

    display_result(
        explanation=result["explanation"],
        deep_dive=result["deep_dive"],
    )


if __name__ == "__main__":
    main()
