1. README.md
# Hydrogen Embrittlement Risk Assessment – Morpho-Root Network Demo

This demonstration corresponds to **Section 5.2** of the paper:  
*"From 'Structural Adjudication' to 'Cognitive Primitive': A Foundational Critique of Wu Jiangxing's Endogenous Security Paradigm from the Perspective of Logographic AI Theory"*.

## Purpose

Using a concrete reasoning task (hydrogen embrittlement risk assessment), this demo empirically illustrates:

1.  **Semantic Common-Mode Failure**: Multiple heterogeneous Token-based AI models can collectively err due to shared statistical learning biases.
2.  **Logic-Level Blocking in Morpho-Root Networks**: Hard constraints prune unsafe inference paths at the reasoning stage, ensuring deterministic safety.
3.  **MSE-Driven Uncertainty Handling**: When information is insufficient, the engine triggers external validation instead of forcing unreliable conclusions.

## Core Mechanisms

| Mechanism | Paper Reference | Implementation |
| :--- | :--- | :--- |
| Morpho-Root triple `r = ⟨S, A, R⟩` | Section 3.2 | `MorphoRoot` class |
| Morpho-Structural Entropy (MSE) | Section 3.3 | `compute_mse()` |
| Hard-constraint logic blocking | Section 3.3 | `check_hard_constraints()` |
| Graph-traversal reasoning | Section 3.3 | `TraverseEngine.infer()` |
| Decision subgraph | Section 3.3 | `DecisionSubgraph` class |

## Test Cases

| Case | Hydrogen | Susceptible Alloy | Tensile Stress | Expected Outcome |
| :--- | :--- | :--- | :--- | :--- |
| Case A | ✅ Yes | ✅ Yes | ✅ Yes | **Yes** (risk exists) |
| Case B | ✅ Yes | ✅ Yes | ❌ No (stress-free) | **No** – blocked |
| Case C | ✅ Yes | ❌ No (austenitic SS) | ✅ Yes | **No** – blocked |
| Case D | ✅ Yes | ❓ Unknown | ❓ Unknown | **Cannot Determine** – validation triggered |

## How to Run

```bash
# Ensure you have Python 3.7+ installed.
python run_demo.py
Output
For each test case, the engine prints a complete decision subgraph showing:
Each traversed node with its MSE value.
Reasoning steps and any hard-constraint blocking events.
Final conclusion and certainty level.
Repository Reference
This code is part of the OpenMorpho project and is located under examples/hydrogen_embrittlement/.
Main Repository: https://github.com/WindSeaAI/OpenMorpho
License
MIT