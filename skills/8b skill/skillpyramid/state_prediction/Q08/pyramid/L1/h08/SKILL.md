---
name: state-prediction-q08-h08
description: |
  Applies color-specific card rearrangement rules using position case detection
---

### Skill: Color-Specific Card Rearrangement Rules with Position Case Detection

**Supported Rules:**
1. **K1 (Green):**  
   - **BOTH_RIGHT** → [reuse skill: detect-position-case-and-move | when: green BOTH_RIGHT | provides: position-based movement]  
   - **SPLIT** → [reuse skill: detect-position-case-and-move | when: green SPLIT | provides: position-based movement]  
   - **Unresolved:** Behavior when both cards are in the left half (BOTH_LEFT) is not observed in this trajectory.

2. **K2 (Red):**  
   - **SPLIT** → [reuse skill: detect-position-case-and-move | when: red SPLIT | provides: position-based movement]  
   - **Unresolved:** Behavior when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT) is not observed.

3. **K3 (Blue):**  
   - **BOTH_LEFT** → [reuse skill: detect-position-case-and-move | when: blue BOTH_LEFT | provides: position-based movement]  
   - **Unresolved:** Behavior when both cards are in the right half (BOTH_RIGHT) or split is not observed.

**Applicability:**  
- These rules are derived from the trajectory **H08** (steps 1–4), where key presses altered the queue based on the color's case (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- The terminal reward (1) confirms the sequence reached the goal, validating the observed effects.  

**Unresolved Cases:**  
- **K1 (Green) in BOTH_LEFT** and **K2 (Red) in BOTH_LEFT/BOTH_RIGHT** remain untested.  
- **K3 (Blue) in BOTH_RIGHT/SPLIT** and **K2 (Red) in BOTH_LEFT** are not covered by the evidence.  

**Note:** The rules are provisional and apply only to the observed cases in this instance. Alternative explanations (e.g., swapping with specific positions) may exist but are not ruled out.
