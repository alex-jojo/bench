---
name: state-prediction-q09-h20
description: |
  Predicts state transitions using position-based rearrangement rules with reuse of card-position-state-and-movement
---

### Provisional Skill for Instance Q09

**Supported Rules:**  
- Uses [reuse skill: card-position-state-and-movement | when: position-based rearrangement | provides: color-state-specific movement] to determine card position states (BOTH_LEFT/BOTH_RIGHT/SPLIT) and apply movement rules for K1/K2/K3.

**Evidence:**  
- Trajectory H20, steps 1–5:  
  - **K2 (Blue) - BOTH_RIGHT**: Reversing left half (positions 1–3) from `[G59, R73, G97]` to `[G97, G59, R73]`.  
  - **K3 (Green) - SPLIT**: Moving right green card (`G97`) to left half (position 3).  
  - **K1 (Red) - SPLIT**: Ambiguous behavior observed in steps 3–4, requiring further validation.  

**Unresolved Cases:**  
- **K1 (Red) - SPLIT**:  
  - Step 3: Pressing K1 on split red cards (`R73` in left, `R6` in right) resulted in `[B15, R73, G97, G59, R6, B53]`.  
  - Step 4: Repeating K1 on split red cards yielded `[G59, B15, R73, G97, R6, B53]`.  
  - **Possibilities**: Swapping halves or moving left card to right half.  

**Applicability Notes:**  
- Rules for K2 and K3 are consistent with observed outcomes.  
- K1's split behavior remains untested and may depend on additional factors.  

**Citation:**  
- Trajectory H20, steps 1–5.  
- Observations of queue transformations before and after key presses.
