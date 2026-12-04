---
name: state-prediction-q11-h11
description: |
  Provisional Skill for Instance Q11
---

### Provisional Skill for Instance Q11

**Observed Rules:**
- **K3 (Blue):**
  - **BOTH_LEFT** (blue cards in positions 1–3): Pressing K3 swaps the first blue card (position 1) with position 4.  
    *(Observed in step 3: Before: B34 (pos 1), B59 (pos 3) → After: B34 (pos 4), B59 (pos 3).)*  
  - **SPLIT** (one blue in left, one in right): Pressing K3 swaps position 3 (left) with position 4 (right).  
    *(Observed in step 4: Before: B34 (pos 1), B59 (pos 3) → After: B59 (pos 3), B34 (pos 4).)*  
  - **BOTH_RIGHT** (blue cards in positions 4–6): Pressing K3 swaps positions 5 and 6.  
    *(Observed in step 6: Before: B59 (pos 4), B34 (pos 5) → After: B59 (pos 4), B34 (pos 6).)*  

- **K2 (Green):**  
  - **SPLIT** (green in positions 3 and 5): Pressing K2 swaps positions 4 and 6.  
    *(Observed in step 2: Before: G26 (pos 3), G18 (pos 5) → After: G26 (pos 3), G18 (pos 5) with R28 (pos 4) ↔ B59 (pos 6).)*  
  - **BOTH_LEFT** (green in positions 1–3): Pressing K2 swaps position 1 with 4 and position 2 with 5.  
    *(Observed in step 5: Before: G18 (pos 1), G26 (pos 2) → After: R32 (pos 1), G18 (pos 2) with B34 (pos 4) ↔ G26 (pos 5).)*  

- **K1 (Red):**  
  - **BOTH_RIGHT** (red in positions 4–6): Pressing K1 swaps position 5 with 2.  
    *(Observed in step 1: Before: R28 (pos 4), R32 (pos 5) → After: R32 (pos 2), R28 (pos 4).)*  

**Unresolved Cases:**  
- K1’s behavior in **SPLIT** or **BOTH_LEFT** states is untested.  
- K2’s behavior in **BOTH_RIGHT** or **SPLIT** states (other than step 2) is untested.  
- K3’s behavior in **SPLIT** or **BOTH_LEFT** states may vary if other configurations are encountered.  

**Applicability:**  
Use the observed rules for the tested states. Avoid assuming consistency for untested cases.  

**Trajectory Evidence:**  
- H11: Steps 1–6 confirm the above rules for K1 (step 1), K2 (steps 2, 5), and K3 (steps 3–6).  
- No contradictions in the observed transitions.  

**Note:** A single example cannot establish an *always* or *never* rule. The skill applies to the tested states only.
