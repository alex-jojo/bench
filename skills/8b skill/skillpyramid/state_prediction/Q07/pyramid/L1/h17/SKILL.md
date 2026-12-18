---
name: state-prediction-q07-h17
description: |
  Skill: Rearrangement Rules for Inspection Colors with delegated card movement
---

### Skill: Rearrangement Rules for Inspection Colors

**Rules for Key Actions Based on Card Positioning:**

1. **K1 (Blue):**
   - **BOTH_LEFT:** Move both Blue cards to the right half (positions 4–6).  
     *Example:* In step 5, Blue cards at positions 1 and 3 (left) were moved to positions 2 and 4 (split).  
   - **BOTH_RIGHT:** Move both Blue cards to the left half (positions 1–3).  
     *Example:* In step 4, Blue cards at positions 1 (left) and 4 (right) were adjusted to positions 1 and 3 (left).  
   - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card movement]  
     *Example:* In step 4, the Blue card at position 4 (right) moved to position 3 (left).

2. **K2 (Red):**
   - **BOTH_LEFT:** Move one Red card to the right half.  
     *Example:* In step 3, Red cards at positions 1 and 3 (left) became positions 3 (left) and 5 (right).  
   - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card movement]  
     *Example:* In step 6, Red cards at positions 1 (left) and 6 (right) became positions 2 (left) and 6 (right).

3. **K3 (Green):**
   - **BOTH_LEFT:** Move one Green card to the right half.  
     *Example:* In step 2, Green cards at positions 1 and 3 (left) became positions 2 (left) and 6 (right).  
   - **SPLIT:** [reuse skill: card-halves-rearrangement | when: split case | provides: cross-half card movement]  
     *Example:* In step 2, the Green card at position 3 (left) moved to position 6 (right).

**Unresolved Cases:**  
- **K1 (BOTH_RIGHT):** In step 1, Blue cards remained in the right half despite the action. This suggests the rule might not strictly apply or requires further data.  
- **K2 (BOTH_RIGHT):** No observed case for both Red cards in the right half.  

**Evidence from Trajectory H17:**  
- The rules are consistent with steps 2, 3, 4, 5, and 6.  
- The terminal reward (1) confirms the goal was achieved, validating the sequence of actions.  

**Applicability:**  
Use these rules to predict card movements for each key based on the initial positions of their associated color. Always check for splits or same-half placements before applying the action.
