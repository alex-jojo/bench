---
name: state-prediction-q04-h20
description: |
  Skill: Card Rearrangement Rules for K2 and K3 in Q04 with SPLIT Case Reuse
---

### Skill: Card Rearrangement Rules for K2 and K3 in Q04 with SPLIT Case Reuse

**Supported Rules:**
1. **K3 (Color B):**
   - **BOTH_LEFT** (both B cards in positions 1–3): Move them to the right half (positions 4–6), pushing left-half cards rightward.  
     *Example:* Trajectory H20, Step 1: B79 and B35 (positions 1–2) → moved to positions 2–3, displacing G15 to position 1.
   - **BOTH_RIGHT** (both B cards in positions 4–6): Split them between left and right halves (e.g., one in position 3, one in 5).  
     *Example:* Trajectory H20, Step 4: B79 (pos4) and B35 (pos6) → moved to positions 3 and 5.
   - **SPLIT** (one B card in each half): [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
     *Example:* Trajectory H20, Step 5: B79 (pos3) and B35 (pos5) → queue unchanged (relocation applied via shared skill).

2. **K2 (Color G):**
   - **BOTH_LEFT** (both G cards in positions 1–3): Move them to the right half.  
     *Example:* Trajectory H20, Step 3: G15 (pos1) and G12 (pos3) → G12 moved to pos4 (right), displacing B79 to pos3.
   - **SPLIT** (one G card in each half): [reuse skill: split-case-right-to-left | when: SPLIT configuration | provides: right card relocation]  
     *Example:* Trajectory H20, Step 2: G15 (pos1) and G12 (pos4) → G12 moved to pos3 (left), displacing B79 to pos6 (right).

**Unresolved Cases:**
- **K2 in BOTH_RIGHT**: Not observed in this trajectory.  
- **K3 in BOTH_LEFT/RIGHT with overlapping card movements**: Requires further testing to confirm consistency.  

**Applicability:**  
These rules apply to the instance Q04, based on trajectory H20. Unresolved cases may require additional data for validation.
