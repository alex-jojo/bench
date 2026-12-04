---
name: state-prediction-q05-h01
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**
- **K1 (B):**  
  - **BOTH_RIGHT:** Move the leftmost B in positions 4–6 to position 1.  
  - **SPLIT:** Move the left B (positions 1–3) to position 6, and the right B (positions 4–6) to position 4.  

- **K2 (R):**  
  - **BOTH_RIGHT:** Move the leftmost R in positions 4–6 to position 2.  

- **K3 (G):**  
  - **BOTH_RIGHT:** Move the leftmost G in positions 4–6 to position 1.  
  - **SPLIT:** Move the right G (positions 4–6) to position 1, and the left G (positions 1–3) to position 2.  
  - **BOTH_LEFT:** Move the rightmost G in positions 1–3 to position 6.  

**Applicability:**  
These rules are derived from observations in trajectory **H01**, where:  
- **K1** acted on split and both-right B cards (steps 4–5).  
- **K2** acted on both-right R cards (step 1).  
- **K3** acted on both-right, split, and both-left G cards (steps 2–3, 6).  

**Unresolved Cases:**  
- **K2** behavior for SPLIT or BOTH_LEFT is untested.  
- **K1** behavior for BOTH_LEFT is untested.  
- **K3** behavior for SPLIT may involve additional swaps not fully confirmed.  

**Evidence:**  
- Trajectory **H01** confirms the above rules for observed cases.  
- No conflicting observations in the provided data.  

**Note:** A single trajectory cannot confirm universal rules, but these patterns are consistent with the evidence.
