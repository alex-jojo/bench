---
name: state-prediction-q02-h12
description: |
  Skill: Rearrangement Rule for Split Colors
---

### Skill: Rearrangement Rule for Split Colors

**Supported Rule:**  
When the color assigned to the key is **split** (one card in the left half, one in the right half), pressing the key **swaps the two cards of that color with the two cards in the opposite half**. This rule applies consistently for the same key and case.

**Applicability:**  
- **Key:** K2 (Green), K1 (Blue), K3 (Red)  
- **Condition:** The color is in a **split** configuration (one card in positions 1–3, one in 4–6).  
- **Effect:** The two cards of the color are swapped with the two cards of the **opposite color** in the opposite half. For example, pressing K2 (Green) when split swaps the Green cards with the two Blue cards in the opposite half.

**Unresolved Cases:**  
- **Split Configuration Ambiguity:** If the split involves a color with a non-opposite color in the opposite half (e.g., pressing K2 when split but the opposite half contains Red cards), the rule may not apply directly.  
- **Non-Split Cases:** The rule does not specify behavior when the color is **both-left** or **both-right**, requiring further testing.  

**Evidence from Trajectory H12:**  
- **Step 6 (K2, Green):** Split Green cards (positions 4 and 5) were swapped with Blue cards (positions 1 and 3), resulting in the goal state.  
- **Step 2 (K1, Blue):** Split Blue cards (positions 3 and 5) were swapped with Green cards (positions 1 and 4), aligning with the rule.  

**Untested Possibility:**  
If the color is split and the opposite half contains cards of a different color (e.g., Red), the rule might still apply, but this requires verification.  

**Conclusion:**  
The rule is supported by observed transitions in H12 but requires further validation for edge cases.
