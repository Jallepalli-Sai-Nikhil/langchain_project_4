import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from langchain_core.runnables import RunnableLambda, RunnablePassthrough

os.environ.setdefault("GEMINI__API_KEY", "test-placeholder-key")

from langchain_project_4 import main as main_module  # noqa: E402
from langchain_project_4.chains import (  # noqa: E402
    deep_dive_chain,
    explanation_chain,
    pipeline,
    prepare_deep_dive_input,
)
from langchain_project_4.models import (  # noqa: E402
    DeepDive,
    Explanation,
    IndustryApplication,
    InternalWorking,
)
from langchain_project_4.prompts import (  # noqa: E402
    base_prompt,
    deep_dive_prompt,
    explanation_prompt,
)
from langchain_project_4.utils import display_result  # noqa: E402


def _sample_explanation() -> Explanation:
    return Explanation(
        topic="Consistent Hashing",
        definition="A distributed hashing scheme that minimizes key remapping when nodes join or leave a cluster.",
        problem_it_solves="Modulo hashing (hash(key) % N) forces most keys to move whenever N changes, causing cache stampedes.",
        explanation="Both nodes and keys are mapped onto a circular hash ring, and each key goes to the next node clockwise.",
        analogy="Guests seated around a circular dining table passing dishes to the next person clockwise.",
        example="Adding a 4th Redis shard only moves roughly 1/4 of keys instead of ~75%.",
    )


def _sample_deep_dive() -> DeepDive:
    return DeepDive(
        internal_working=InternalWorking(
            overview="Nodes and keys share a fixed 32-bit or 64-bit integer ring space.",
            key_components=[
                "Hash ring (0 to 2^32 - 1)",
                "Virtual nodes (vnodes)",
                "Sorted ring index (binary search / TreeMap)",
            ],
            steps=[
                "Hash each physical node multiple times to place virtual nodes on the ring.",
                "Hash the incoming key using the same hash function.",
                "Binary search the ring for the first node hash >= key hash (wrapping around to 0).",
            ],
        ),
        pros=[
            "Minimal key movement (~K/N) on scaling events.",
            "Virtual nodes smooth out uneven load distribution.",
        ],
        cons=[
            "Hot keys still overload a single owner node unless mitigated.",
            "Maintaining ring membership state across clients adds coordination complexity.",
        ],
        industry_applications=[
            IndustryApplication(
                sector_or_system="Distributed Databases (Amazon Dynamo, Apache Cassandra)",
                use_case="Partitioning data across storage nodes without global re-sharding.",
                impact="Enables horizontal scaling and predictable rebalancing during node failures.",
            )
        ],
    )


class TestPromptsAndModels(unittest.TestCase):
    def test_prompt_composition_and_partial_variables(self) -> None:
        self.assertEqual(base_prompt.input_variables, ["audience"])
        self.assertEqual(explanation_prompt.input_variables, ["question"])
        self.assertEqual(sorted(deep_dive_prompt.input_variables), ["explanation", "topic"])

        messages = explanation_prompt.format_messages(question="What is consistent hashing?")
        self.assertEqual(len(messages), 3)
        self.assertIn("software engineer", messages[0].content)
        self.assertIn("What is consistent hashing?", messages[2].content)

    def test_prepare_deep_dive_input(self) -> None:
        explanation = _sample_explanation()
        prepared = prepare_deep_dive_input(explanation)

        self.assertEqual(prepared["topic"], "Consistent Hashing")
        parsed = Explanation.model_validate_json(prepared["explanation"])
        self.assertEqual(parsed, explanation)


class TestPipelineAndDisplay(unittest.TestCase):
    def test_pipeline_structure_exists(self) -> None:
        self.assertIsNotNone(explanation_chain)
        self.assertIsNotNone(deep_dive_chain)
        self.assertIsNotNone(pipeline)

    def test_composed_pipeline_flow(self) -> None:
        sample_exp = _sample_explanation()
        sample_dd = _sample_deep_dive()

        fake_explanation_chain = explanation_prompt | RunnableLambda(lambda _: sample_exp)
        fake_deep_dive_chain = deep_dive_prompt | RunnableLambda(lambda _: sample_dd)

        composed = fake_explanation_chain | {
            "explanation": RunnablePassthrough(),
            "deep_dive": RunnableLambda(prepare_deep_dive_input) | fake_deep_dive_chain,
        }

        result = composed.invoke({"question": "Explain consistent hashing"})
        self.assertEqual(result["explanation"], sample_exp)
        self.assertEqual(result["deep_dive"], sample_dd)

    def test_display_result_contains_all_sections(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            display_result(_sample_explanation(), _sample_deep_dive())
        output = buf.getvalue()

        for section in (
            "TOPIC: Consistent Hashing",
            "[DEFINITION]",
            "[PROBLEM IT SOLVES / NECESSITY]",
            "[EXPLANATION]",
            "[ANALOGY]",
            "[PRACTICAL EXAMPLE]",
            "INTERNAL WORKING",
            "Key Components:",
            "Step-by-Step Flow:",
            "PROS & CONS",
            "Pros:",
            "Cons / Trade-offs:",
            "INDUSTRY APPLICATIONS",
            "Distributed Databases",
        ):
            self.assertIn(section, output)

    def test_main_cli_arg_invokes_pipeline_and_displays(self) -> None:
        sample_exp = _sample_explanation()
        sample_dd = _sample_deep_dive()
        buf = io.StringIO()

        captured_inputs: list[dict[str, str]] = []

        def fake_pipeline(payload: dict[str, str]) -> dict[str, object]:
            captured_inputs.append(payload)
            return {"explanation": sample_exp, "deep_dive": sample_dd}

        with (
            patch.object(sys, "argv", ["qa", "Explain", "consistent", "hashing"]),
            patch.object(main_module, "pipeline", RunnableLambda(fake_pipeline)),
            redirect_stdout(buf),
        ):
            main_module.main()

        self.assertEqual(captured_inputs, [{"question": "Explain consistent hashing"}])
        self.assertIn("INDUSTRY APPLICATIONS", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
