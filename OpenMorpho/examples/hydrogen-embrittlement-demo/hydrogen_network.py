"""
hydrogen_network.py

Defines the Morpho-Root network for the hydrogen embrittlement (HE) risk assessment task.
This network encodes the causal logic: HE_Risk ⇐ Hydrogen AND Susceptible_Alloy AND Tensile_Stress.

Corresponds to the experimental setup in Section 5.2 of the paper.
"""

from morpho_core import MorphoRoot, MorphoGraph


def build_hydrogen_network() -> MorphoGraph:
    """
    Build and return the hydrogen embrittlement Morpho-Root network.

    The network contains four nodes representing the three necessary conditions
    and the final risk assessment. Edges represent the causal "necessary_condition"
    relationships.

    Returns:
        A MorphoGraph instance representing the HE network.
    """
    graph = MorphoGraph()

    # --- 1. Hydrogen Environment Node ---
    hydrogen_env = MorphoRoot(
        S="root_hydrogen_env",
        name="Hydrogen Environment",
        A={
            'type': 'environmental_factor',
            'description': 'Diffusible hydrogen is present in the environment.',
            'hard_constraints': [],
            'possible_values': [True, False, None]
        },
        R=[]
    )
    graph.add_node(hydrogen_env)

    # --- 2. Susceptible Alloy Node ---
    susceptible_alloy = MorphoRoot(
        S="root_susceptible_alloy",
        name="Susceptible Alloy",
        A={
            'type': 'material_property',
            'description': 'The material is susceptible to hydrogen embrittlement (e.g., high-strength steel).',
            'hard_constraints': [],
            'possible_values': [True, False, None]
        },
        R=[]
    )
    graph.add_node(susceptible_alloy)

    # --- 3. Tensile Stress Node ---
    tensile_stress = MorphoRoot(
        S="root_tensile_stress",
        name="Tensile Stress",
        A={
            'type': 'mechanical_condition',
            'description': 'Tensile stress is present on the component.',
            'hard_constraints': [],
            'possible_values': [True, False, None]
        },
        R=[]
    )
    graph.add_node(tensile_stress)

    # --- 4. Hydrogen Embrittlement Risk Node (Target Node) ---
    he_risk = MorphoRoot(
        S="root_he_risk",
        name="Hydrogen Embrittlement Risk",
        A={
            'type': 'risk_assessment',
            'description': 'The component is at risk of hydrogen embrittlement.',
            # Hard constraints that trigger logic-level blocking
            'hard_constraints': [
                'not_applicable_when_no_stress',
                'not_applicable_when_not_susceptible'
            ],
            'requires_validation': True
        },
        R=[]
    )
    graph.add_node(he_risk)

    # --- Add Causal Edges (Necessary Conditions) ---
    # HE_Risk ⇐ Hydrogen_Environment AND Susceptible_Alloy AND Tensile_Stress

    graph.add_edge(
        from_id="root_hydrogen_env",
        to_id="root_he_risk",
        relation_type="necessary_condition",
        weight=0.8,
        is_causal=True
    )
    graph.add_edge(
        from_id="root_susceptible_alloy",
        to_id="root_he_risk",
        relation_type="necessary_condition",
        weight=0.8,
        is_causal=True
    )
    graph.add_edge(
        from_id="root_tensile_stress",
        to_id="root_he_risk",
        relation_type="necessary_condition",
        weight=0.8,
        is_causal=True
    )

    return graph


def get_node_descriptions() -> Dict[str, str]:
    """Return a dictionary of human-readable descriptions for all nodes."""
    return {
        "root_hydrogen_env": "Diffusible hydrogen present",
        "root_susceptible_alloy": "Material is susceptible to HE",
        "root_tensile_stress": "Tensile stress exists",
        "root_he_risk": "Hydrogen embrittlement risk"
    }