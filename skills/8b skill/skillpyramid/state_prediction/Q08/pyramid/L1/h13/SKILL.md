---
name: state-prediction-q08-h13
description: |
  Applies color-based card rearrangement rules using position-case detection with shared movement logic
---

## Provisional Skill for Instance Q08

**Supported Rules:**
1. **K2 (R) with BOTH_LEFT case:**  
   - **Trigger:** Press K2 when both R cards are in positions 1–3.  
   - **Action:** [reuse skill: detect-position-case-and-move | when: K2 pressed | provides: position-case movement]  
   - **Observation:** In step 1, R cards moved to positions 2 and 4 after pressing K2.  

2. **K3 (B) with SPLIT case:**  
   - **Trigger:** Press K3 when B cards are split between left and right halves.  
   - **Action:** [reuse skill: detect-position-case-and-move | when: K3 pressed | provides: position-case movement]  
   - **Observation:** In step 2, B cards moved to positions 4 and 6 after pressing K3.  

**Unresolved Cases:**  
- **K3 (B) with BOTH_RIGHT case:**  
  - **Observation:** Pressing K3 while both B cards were in the right half (positions 4 and 6) caused indirect rearrangements of non-B cards.  
  - **Possibility:** The action may affect non-B cards in the left half, but the exact rule is unclear.  

**Terminal Outcome:**  
- The sequence of steps (K2 → K3 → K3 → K3) achieved the goal within the budget, confirming the effectiveness of the observed rules for K2 (BOTH_LEFT) and K3 (SPLIT).  

**Caveats:**  
- The behavior of K3 in BOTH_RIGHT cases remains untested and could vary. Further trajectories are needed to validate or refine this rule.  
- Assumes consistent rearrangement rules for the same key and case, as per problem constraints.  

**Example Trajectory:**  
- **H13:** Steps 1–4 demonstrate the validity of the above rules for K2 (BOTH_LEFT) and K3 (SPLIT). The terminal reward confirms the rules' success in achieving the goal.
