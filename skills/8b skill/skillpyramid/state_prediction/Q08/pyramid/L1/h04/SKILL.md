---
name: state-prediction-q08-h04
description: |
  Skill: Task-specific card rearrangement rules for K1 (G) and K2 (R) using position-case detection
---

### Skill: Task-specific card rearrangement rules for K1 (G) and K2 (R) using position-case detection

**Supported Rules:**
1. **K2 (R) with BOTH_RIGHT (cards in positions 4–6):**  
   - [reuse skill: detect-position-case-and-move | when: R cards in positions 4–6 | provides: position-case detection and movement]  
   - *Observed in Step 1 (initial R positions 4 and 6 → swapped with positions 3 and 5).*

2. **K1 (G) with BOTH_RIGHT (cards in positions 5–6):**  
   - [reuse skill: detect-position-case-and-move | when: G cards in positions 5–6 | provides: position-case detection and movement]  
   - *Observed in Step 4 (G at position 5 → moved to position 1).*

3. **K1 (G) with SPLIT (one card in left half, one in right):**  
   - [reuse skill: detect-position-case-and-move | when: G cards in split positions | provides: position-case detection and movement]  
   - *Observed in Step 2 (G at position 5 → moved to position 6).*

**Applicability:**  
These rules apply to the specific cases and key presses in the trajectory **H04**, which achieved the goal state within the budget. Other cases (e.g., SPLIT for K2) are untested and may follow different rules.  

**Unresolved Cases:**  
- **K2 (R) in SPLIT (cards in left and right halves):**  
  - Observed in Step 3 (R at positions 3 and 5 → swapped with positions 2 and 4).  
  - Alternative explanations (e.g., shifting left/right) remain possible.  
- **K1 (G) in SPLIT (cards in positions 1 and 6):**  
  - Observed in Step 5 (G at position 1 → moved to position 4).  
  - Rule ambiguity persists (e.g., middle shift vs. end placement).  

**Caveats:**  
- Rules are provisional and derived from a single trajectory.  
- Other color/key combinations (e.g., K3/B) and cases are untested.  
- Unrecorded transitions in failed episodes may suggest additional rules.  

This skill is applicable to future tasks in the same instance **Q08** under the observed conditions.
