from pydantic import BaseModel, Field
from typing import Optional


class SmileyOptions(BaseModel):
    max_hbond_donors: Optional[int] = Field(
        None,
        description="Upper bound k for number of hydrogen bond donors (≤ k H-bond donors).",
    )
    max_hbond_acceptors: Optional[int] = Field(
        None,
        description="Upper bound k for number of hydrogen bond acceptors (≤ k H-bond acceptors).",
    )
    max_molecular_weight: Optional[float] = Field(
        None, description="Maximum allowed molecular weight (≤ k molecular weight)."
    )
    max_clogp: Optional[float] = Field(
        None, description="Maximum allowed calculated LogP (≤ k cLogP)."
    )
    rotatable_bonds_in_range: bool = Field(
        False,
        description="Constraint requiring rotatable bond count to lie in a specific range.",
    )
    fraction_sp3_in_range: bool = Field(
        False,
        description="Constraint requiring fraction sp³ to lie within a given range.",
    )
    tpsa_in_range: bool = Field(
        False,
        description="Constraint requiring TPSA (topological polar surface area) to be in a given range.",
    )
    no_bad_smarts: bool = Field(
        False, description="Requires absence of SMARTS patterns deemed undesirable."
    )
    absence_of_macrocycle: bool = Field(
        False, description="Requires that the molecule contains no macrocyclic ring."
    )
    absence_of_warhead_smarts: bool = Field(
        False,
        description="Requires excluding any SMARTS patterns associated with reactive warheads.",
    )
    lipinski_rule_of_five: bool = Field(
        False, description="Requires molecule to satisfy Lipinski's Rule of Five."
    )
    presence_of_warhead_smarts: bool = Field(
        False,
        description="Requires presence of reactive warhead-associated SMARTS patterns.",
    )
    presence_of_enamine_substructures: bool = Field(
        False,
        description="Requires presence of substructures commonly found in Enamine building blocks.",
    )
    presence_of_macrocycle: bool = Field(
        False, description="Requires the molecule to contain a macrocycle."
    )
    rule_of_three: bool = Field(
        False,
        description="Requires molecule to satisfy the Rule-of-Three for fragment-like molecules.",
    )
    exact_hbond_donors: Optional[int] = Field(
        None, description="Requires exactly k H-bond donors (exactly k)."
    )
    exact_hbond_acceptors: Optional[int] = Field(
        None, description="Requires exactly k H-bond acceptors (exactly k)."
    )

    def stringify(self) -> str:
        parts = []

        # --- Numeric "≤ k" constraints ---
        if self.max_hbond_donors is not None:
            parts.append(f"<= {self.max_hbond_donors} H-bond donors")

        if self.max_hbond_acceptors is not None:
            parts.append(f"<= {self.max_hbond_acceptors} H-bond acceptors")

        if self.max_molecular_weight is not None:
            parts.append(f"<= {self.max_molecular_weight} molecular weight")

        if self.max_clogp is not None:
            parts.append(f"<= {self.max_clogp} logP")

        # --- EXACT "k" constraints ---
        if self.exact_hbond_donors is not None:
            parts.append(f"exactly {self.exact_hbond_donors} H-bond donors")

        if self.exact_hbond_acceptors is not None:
            parts.append(f"exactly {self.exact_hbond_acceptors} H-bond acceptors")

        # --- Boolean constraints ---
        if self.no_bad_smarts:
            parts.append("no bad SMARTS")
        if self.absence_of_macrocycle:
            parts.append("no macrocycles")
        if self.absence_of_warhead_smarts:
            parts.append("no warhead-related SMARTS")
        if self.lipinski_rule_of_five:
            parts.append("Lipinski rule-of-five compliant")
        if self.presence_of_warhead_smarts:
            parts.append("contains warhead SMARTS")
        if self.presence_of_enamine_substructures:
            parts.append("contains Enamine-like substructures")
        if self.presence_of_macrocycle:
            parts.append("contains a macrocycle")
        if self.rule_of_three:
            parts.append("rule-of-three compliant")

        # Final assembly
        if parts:
            return (
                "Output a SMILES string for a drug-like molecule with the following properties: "
                + ", ".join(parts)
                + ":"
            )
        return "Output a SMILES string for a drug-like molecule."
