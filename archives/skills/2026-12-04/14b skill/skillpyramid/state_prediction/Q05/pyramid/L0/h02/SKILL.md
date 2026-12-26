---
name: state-prediction-q05-h02
description: |
  Provisional Skill for Instance Q05
---

### Provisional Skill for Instance Q05

**Supported Rules:**

- **K1 (B):**
  - **BOTH_LEFT**: Swap positions 3 and 5 (observed in step 5: [B8, B47, G37, R10, R45, G44] → [B8, B47, R45, R10, G37, G44]).
  - **BOTH_RIGHT**: Swap positions 1 and 4 (observed in step 3: [G37, R10, R45, B47, B8, G44] → [B47, G37, R10, R45, B8, G44]).

- **K2 (R):**
  - **BOTH_LEFT**: Swap position 1 with 4, and shift red cards to positions 2 and 3 (observed in step 1: [R10, R45, G37, B8, G44, B47] → [B47, R10, R45, G37, B8, G44]).

- **K3 (G):**
  - **BOTH_RIGHT**: Swap positions 1 and 4 (observed in step 2: [B47, R10, R45, G37, B8, G44] → [G37, R10, R45, B47, B8, G44]).
  - **SPLIT**: Swap positions 1 and 5, and positions 2 and 4 (observed in step 4: [B47, G37, R10, R45, B8, G44] → [B8, B47, G37, R10, R45, G44]).

**Applicability:**  
These rules apply when the respective key's color cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT). The effects are deterministic based on the observed trajectory.

**Unresolved Cases:**  
- **K3 (G)**: The SPLIT case is only observed once; further testing is needed to confirm consistency.  
- **K1 (B)**: The SPLIT case (blues in both halves) is untested.  
- **K2 (R)**: Effects when red cards are not in the left half (e.g., SPLIT or BOTH_RIGHT) are untested.  

**Trajectory Evidence:**  
- **H02**: Confirms rules for K1 (BOTH_LEFT, BOTH_RIGHT), K2 (BOTH_LEFT), and K3 (BOTH_RIGHT, SPLIT).  
- **No contradictions** in the observed transitions.  

**Note:** A single example does not confirm universal rules, but the observed patterns align with the trajectory's success.
