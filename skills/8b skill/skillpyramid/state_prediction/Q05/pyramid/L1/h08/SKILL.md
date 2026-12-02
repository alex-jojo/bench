---
name: state-prediction-q05-h08
description: |
  Skill: Rearrangement Rules for Key Presses with Shared Logic
---

### Skill: Rearrangement Rules for Key Presses with Shared Logic

**Supported Rules:**
- **Split Case (one card in each half):** [reuse skill: color-position-rearrangement | when: split | provides: position-based swap]
- **Both in Right Half:** [reuse skill: color-position-rearrangement | when: both-right | provides: position-based move]

**Unresolved Cases:**
- **Both in Left Half:** No evidence in the trajectory supports a rule for this scenario. The initial queue had B cards at positions 1 and 6 (split), and later steps involved split or right-half cases.  

**Applicability:**  
These rules apply to keys **K1, K2, and K3** when their assigned colors (B, R, G) meet the specified positional conditions.  

**Citations:**  
- `H08` steps 1–2 (K2) and step 3 (K3) demonstrate split-case behavior.  
- `H08` step 4 (K1) shows movement of a left card to the right half, aligning with the split rule.  

**Note:** This skill is provisional and does not address cases where both cards are in the left half or other untested scenarios.
