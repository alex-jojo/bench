---
name: state-prediction-q07-h09
description: |
  Skill: Rearrangement Rules for Keys K1, K2, K3 with shared card movement logic
---

### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (Blue):**  
   [reuse skill: card-halves-rearrangement | when: split case for blue | provides: half-specific movement]  
   *Example:* Step 4: Pressing K1 when both blue cards are in positions 5 and 6 left the queue unchanged.  

2. **K2 (Red):**  
   [reuse skill: card-halves-rearrangement | when: split case for red | provides: half-specific movement]  
   *Note:* Conflicting outcomes (left/right movement) require further data to determine a consistent rule.  

3. **K3 (Green):**  
   [reuse skill: card-halves-rearrangement | when: split case for green | provides: half-specific movement]  
   *Observation:* Step 1: Green cards at positions 2 (left) and 4 (right) remained in their positions, but blue cards at positions 3 and 6 swapped. This implies K3 may affect other colors or have a unique rule not yet identified.  

**Unresolved Cases:**  
- **K3 Split Case:** The action's effect on green cards is unclear. The observed change involved blue cards, suggesting potential interaction with other colors or an untested rule.  
- **K2 Split Case:** Conflicting outcomes (left/right movement) require further data to determine a consistent rule.  

**Applicability:**  
These rules apply to the observed trajectory (H09) and are derived from the provided steps. Alternative explanations exist for unresolved cases, but the evidence from the trajectory does not rule them out.
