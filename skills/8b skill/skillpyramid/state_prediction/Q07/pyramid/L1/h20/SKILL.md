---
name: state-prediction-q07-h20
description: |
  Color-Specific Rearrangement Rules with Case Handling
---

### Skill: Color-Specific Rearrangement Rules with Case Handling

**Supported Rules:**  
1. **Splitting on Same-Half Cards:**  
   - When both cards of a color are in the same half (BOTH_LEFT or BOTH_RIGHT), pressing the corresponding key **splits** them (one in each half).  
   - Example: Pressing **K1 (B)** on ["B62", "R25", "B67", ...] (B in positions 1 and 3) splits them to positions 2 and 4.  

2. **Merging Split Cards:**  
   - When cards of a color are split (one in each half), pressing the key **moves them to the same half**.  
   - For **K3 (G)**: Split cards are moved to the **right half** (e.g., from positions 1 and 5 to 1 and 6).  
   - For **K2 (R)**: Split cards are moved to the **right half** (e.g., from positions 3 and 6 to 4 and 6).  

**Unresolved Cases:**  
- **Direction of Merge for Split Cards:**  
  - The trajectory does not clarify whether **K1 (B)** or other keys move split cards to the **left** or **right**. For example, pressing **K1** on ["G62", "B62", "R25", "B67", ...] (B in positions 2 and 4) leaves them unchanged, suggesting possible ambiguity or context-dependent behavior.  
- **Edge Cases:**  
  - If both cards are in the **middle** (positions 3 and 4), the rule for merging is untested.  

**Applicability:**  
- These rules apply to the observed trajectory (H20) and the inspection_colors mapping. They are **not universally guaranteed** but are supported by the evidence.  

**Citations:**  
- Trajectory H20: Steps 1–5 demonstrate splitting and merging behavior for K1, K2, and K3.  
- Unresolved cases (e.g., K1 merging direction) are not ruled out by the provided data.

## Workflow
1. [reuse skill: color-position-case-handling | when: determining card position cases | provides: BOTH_LEFT/BOTH_RIGHT/SPLIT classification]  
2. Based on the classified case and inspection_colors mapping, apply transformation rules:  
   - For **BOTH_LEFT** or **BOTH_RIGHT**: Split cards to opposite halves.  
   - For **SPLIT**: Merge cards to the right half (for K2/R and K3/G).  
   - For **K1/B**: Merge direction remains unresolved (see constraints).  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.  
- Relies on color-position-case-handling for case classification and basic transformation logic.  

## Output
- Updated queue state after applying the transformation based on the color and case.
