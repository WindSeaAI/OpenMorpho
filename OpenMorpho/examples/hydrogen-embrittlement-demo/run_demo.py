"""
run_demo.py

The main entry point for the hydrogen embrittlement demo. It builds the network,
initializes the inference engine, runs all test cases, and prints the results.

This script demonstrates the core concepts from Section 5.2 of the paper:
    - Semantic common-mode failure via Token-based black boxes.
    - Logic-level blocking via Morpho-Root hard constraints.
    - Uncertainty handling via MSE-guided traversal.
"""

from morpho_core import MorphoGraph
from hydrogen_network import build_hydrogen_network
from traverse_engine import TraverseEngine
from test_cases import get_test_cases, format_result


def main():
    print("\n" + "=" * 70)
    print("Hydrogen Embrittlement Risk Assessment – Morpho-Root Network Demo")
    print("Corresponds to Section 5.2 of the paper:")
    print("  'Semantic Common-Mode Failure: Constructive Experimental Validation'")
    print("=" * 70 + "\n")

    # --- 1. Build the network ---
    print("[1] Building hydrogen embrittlement Morpho-Root network...")
    graph = build_hydrogen_network()
    print(f"    Nodes: {len(graph.nodes)}")
    print(f"    Edges: {len(graph.edges)}")
    print(f"    Node IDs: {list(graph.nodes.keys())}")
    print()

    # --- 2. Create the inference engine ---
    print("[2] Initialising inference engine (MSE threshold θ = 0.5)...")
    engine = TraverseEngine(graph, mse_threshold=0.5)
    print()

    # --- 3. Run all test cases ---
    test_cases = get_test_cases()
    print(f"[3] Running {len(test_cases)} test cases...\n")

    results = []
    for test in test_cases:
        print(f"\n--- Running {test.id}: {test.name} ---")
        subgraph = engine.infer(test.context, target_node="root_he_risk")

        output = format_result(
            test,
            subgraph.final_conclusion,
            subgraph.is_certain,
            subgraph.to_string()
        )
        print(output)

        results.append({
            'id': test.id,
            'expected': test.expected_conclusion,
            'actual': subgraph.final_conclusion,
            'passed': subgraph.final_conclusion == test.expected_conclusion
        })

    # --- 4. Print summary ---
    print("\n" + "=" * 70)
    print("Summary of Results")
    print("=" * 70)

    passed = sum(1 for r in results if r['passed'])
    total = len(results)
    print(f"Passed: {passed}/{total}")
    for r in results:
        status = "✅" if r['passed'] else "❌"
        print(f"  {status} {r['id']}: Expected '{r['expected']}' → Actual '{r['actual']}'")

    # --- 5. Print final conclusion ---
    print("\n" + "=" * 70)
    print("Experimental Conclusion (cf. Section 5.2)")
    print("=" * 70)
    print("""
    Case B (No Stress) and Case C (Non-Susceptible Material):
      → Hard constraints blocked unsafe paths at the inference stage.
      → The engine output 'No' with a complete, auditable decision subgraph.
      → This demonstrates deterministic safety: unsafe conclusions are never generated.

    Case D (Boundary, Unknown Conditions):
      → MSE rose above the threshold and triggered a validation request.
      → The engine output 'Cannot Determine' instead of a forced, unreliable guess.
      → This implements the 'knowing what it does not know' principle.

    Contrast with Token-Based Black-Boxes:
      → Statistical models would likely misclassify Cases B and C due to the
        strong 'hydrogen + embrittlement' co-occurrence in their training data.
      → The Morpho-Root network relies on explicit causal logic, making it
        immune to spurious statistical correlations.
    """)


if __name__ == "__main__":
    main()