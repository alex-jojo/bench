---
name: state-prediction-q09-h12
description: |
  Skill: Key Press Effects Based on Color Positioning with Reused Logic
---

### Skill: Key Press Effects Based on Color Positioning

**Rules:**
1. **K1 (Red) - BOTH_LEFT (both red cards in positions 1–3):**  
   [reuse skill: card-position-state-and-movement | when: K1 BOTH_LEFT | provides: position-based rearrangement]  
   *Example:* In trajectory H12, pressing K1 when red cards were at positions 2 and 3 (BOTH_LEFT) moved R61 (position 3) to position 6 and B87 (position 6) to position 3.  

2. **K3 (Green) - SPLIT (one green card in each half):**  
   [reuse skill: card-position-state-and-movement | when: K3 SPLIT | provides: position-based rearrangement]  
   *Example:* In H12, pressing K3 when green cards were at positions 1 and 5 (SPLIT) moved G39 (position 5) to position 4.  

**Applicability:**  
- These rules apply consistently for the same key and case (BOTH_LEFT/SPLIT) observed in **H12**.  
- **Unresolved Cases:**  
  - **K1 - BOTH_RIGHT** (both red cards in positions 4–6) or **K2 (Blue)** effects are not tested here.  
  - **K3 - BOTH_LEFT** or **BOTH_RIGHT** scenarios may require additional rules.  

**Evidence:**  
- Trajectory **H12** demonstrates successful rearrangement using these rules within the budget (7 steps).  
- The terminal reward (1) confirms the rules enabled reaching the goal.  

**Note:** This skill captures observed effects but does not generalize to untested cases (e.g., K2 or other color configurations).
