"""
morpho_core.py

Core data structures for the Morpho-Root framework, including the Morpho-Root triple,
the semantic graph, and functions for computing Morpho-Structural Entropy (MSE)
and checking hard constraints.

Corresponds to Sections 3.2 and 3.3 of the paper.
"""

import math
from typing import Dict, List, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum


class ConstraintLevel(Enum):
    """Defines the severity level of a constraint."""
    HARD = "hard"
    SOFT = "soft"


@dataclass
class MorphoRoot:
    """
    Represents a Morpho-Root cognitive primitive.

    Formal definition: r = ⟨S, A, R⟩
    - S: Symbolic identifier (unique string)
    - A: Attribute set (semantic features, physical properties, hard constraints)
    - R: Relation functions (predefined logical connections to other roots)
    """
    S: str
    name: str
    A: Dict[str, Any]
    R: List[Dict]  # Each dict: {'target': str, 'relation_type': str, 'weight': float, ...}

    def get_attribute(self, key: str, default=None):
        """Safely retrieve an attribute from the attribute set."""
        return self.A.get(key, default)

    def has_hard_constraint(self, constraint_key: str) -> bool:
        """Check if a specific hard constraint is present."""
        constraints = self.A.get('hard_constraints', [])
        return constraint_key in constraints


@dataclass
class MorphoGraph:
    """
    Represents a Morpho-Root semantic network as a directed graph.
    Nodes are MorphoRoot instances, edges are relation functions.
    """
    nodes: Dict[str, MorphoRoot] = field(default_factory=dict)
    edges: List[Tuple[str, str, Dict]] = field(default_factory=list)  # (from_id, to_id, attrs)

    def add_node(self, root: MorphoRoot):
        """Add a node to the graph."""
        self.nodes[root.S] = root

    def add_edge(self, from_id: str, to_id: str, relation_type: str,
                 weight: float = 1.0, is_causal: bool = False, is_inhibitory: bool = False):
        """Add a directed edge between two nodes."""
        self.edges.append((from_id, to_id, {
            'relation_type': relation_type,
            'weight': weight,
            'is_causal': is_causal,
            'is_inhibitory': is_inhibitory
        }))

    def get_outgoing_edges(self, node_id: str) -> List[Tuple[str, str, Dict]]:
        """Get all outgoing edges from a node."""
        return [(f, t, a) for f, t, a in self.edges if f == node_id]

    def get_incoming_edges(self, node_id: str) -> List[Tuple[str, str, Dict]]:
        """Get all incoming edges to a node."""
        return [(f, t, a) for f, t, a in self.edges if t == node_id]


def compute_mse(graph: MorphoGraph, node_id: str) -> float:
    """
    Compute the Morpho-Structural Entropy (MSE) for a given node.

    Formula: H(v) = -∑_{e∈N(v)} p(e) log p(e)
    where p(e) is the normalized certainty weight of outgoing edges.

    Higher MSE indicates greater uncertainty in the local neighborhood.

    Args:
        graph: The MorphoGraph instance.
        node_id: The ID of the target node.

    Returns:
        The computed MSE value (float).
    """
    outgoing = graph.get_outgoing_edges(node_id)
    if not outgoing:
        return 0.0

    weights = [attrs.get('weight', 0.5) for _, _, attrs in outgoing]
    total = sum(weights)
    if total == 0:
        return 0.0

    probs = [w / total for w in weights]
    entropy = -sum(p * math.log(p) if p > 0 else 0 for p in probs)
    return entropy


def check_hard_constraints(graph: MorphoGraph, node_id: str, context: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Check if any hard constraint on the target node is violated in the given context.

    This function implements the logic-level blocking mechanism described in the paper.

    Args:
        graph: The MorphoGraph instance.
        node_id: The ID of the node whose constraints are being checked.
        context: A dictionary containing the current inference context.

    Returns:
        A tuple (passed, reason), where:
        - passed (bool): True if all constraints are satisfied, False if blocked.
        - reason (str): A human-readable explanation if blocked, else an empty string.
    """
    node = graph.nodes.get(node_id)
    if not node:
        return True, ""

    hard_constraints = node.A.get('hard_constraints', [])

    for constraint in hard_constraints:
        # Constraint: The node requires tensile stress to be active.
        if constraint == "requires_stress":
            if context.get('stress_present') is False:
                return False, f"Hard constraint violated: {node.name} requires tensile stress, but stress is absent."

        # Constraint: The node requires a susceptible material.
        elif constraint == "requires_susceptible_material":
            if context.get('is_susceptible') is False:
                return False, f"Hard constraint violated: {node.name} requires a susceptible alloy, but the material is not susceptible."

        # Constraint: The node requires hydrogen to be present.
        elif constraint == "requires_hydrogen":
            if context.get('hydrogen_present') is False:
                return False, f"Hard constraint violated: {node.name} requires diffusible hydrogen, but none is present."

        # Constraint: Risk is not applicable when there is no stress.
        elif constraint == "not_applicable_when_no_stress":
            if context.get('stress_present') is False and context.get('_inferring_risk') is True:
                return False, f"Hard constraint blocked: No tensile stress → {node.name} cannot hold."

        # Constraint: Risk is not applicable when the material is not susceptible.
        elif constraint == "not_applicable_when_not_susceptible":
            if context.get('is_susceptible') is False and context.get('_inferring_risk') is True:
                return False, f"Hard constraint blocked: Non-susceptible material → {node.name} cannot hold."

    return True, ""