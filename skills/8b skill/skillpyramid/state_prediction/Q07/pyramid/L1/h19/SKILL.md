---
name: state-prediction-q07-h19
description: |
  Skill: Rearrangement Rules for Keys K2 and K3 Based on Trajectory H19 with Reusable Halves Operation
---

### Skill: Rearrangement Rules for Keys K2 and K3 Based on Trajectory H19

**Supported Rules:**

1. **Key K3 (Color G):**
   - **BOTH_LEFT:** Move the right G card to the end of the right half (position 6).  
     *Example:* In step 3, G28 (position 2) stays, and G80 (position 1) moves to position 6.
   - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case detected | provides: left-right card swap]  
     *Example:* In step 1, G28 (position 6) moves to position 3.
   - **BOTH_RIGHT:** Move the left G card to the start of the right half (position 4).  
     *Example:* In step 5, G28 (position 5) moves to position 4.

2. **Key K2 (Color R):**
   - **BOTH_RIGHT:** [reuse skill: card-halves-rearrangement | when: split case detected | provides: left-right card swap]  
     *Example:* In step 2, R82 (position 4) moves to position 3.

**Unresolved Cases:**
- **Key K2 (BOTH_LEFT):** Step 4 shows no visible change in R card positions despite pressing K2. This could indicate an untested scenario or an error in observation. Further evidence is needed to confirm the rule.
- **Key K1 (Color B):** No steps involving K1 are present in the trajectory, so its rules remain undetermined.

**Applicability:**  
These rules apply to the observed cases in trajectory H19. Unresolved cases (e.g., K2's BOTH_LEFT) require additional data for validation. The goal state is achieved using these rules, confirming their partial correctness.
