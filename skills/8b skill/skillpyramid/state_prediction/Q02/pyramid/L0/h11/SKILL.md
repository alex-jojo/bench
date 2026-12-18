---
name: state-prediction-q02-h11
description: |
  Skill: Rearrangement Rules for Key Presses in Instance Q02
---

### Skill: Rearrangement Rules for Key Presses in Instance Q02

**Supported Rules:**
1. **K1 (Blue) - BOTH_RIGHT**:  
   - **Rule**: Swap the two blue cards with positions 3 and 5.  
   - **Applicability**: When both blue cards are in positions 4–6 (right half).  
   - **Example**: Trajectory `H11` (Step 1): Blue cards at positions 4 (B38) and 6 (B10) → after swap, B38 moves to 3, B10 to 5.  

2. **K2 (Green) - BOTH_RIGHT**:  
   - **Rule**: Swap the leftmost green card (position 4) with position 5.  
   - **Applicability**: When both green cards are in positions 4–6 (right half).  
   - **Example**: Trajectory `H11` (Step 4): Green cards at 4 (G76) and 6 (G26) → G76 moves to 5, B10 (originally at 5) moves to 4.  

3. **K3 (Red) - BOTH_LEFT**:  
   - **Rule**: Swap the leftmost red card with position 3.  
   - **Applicability**: When both red cards are in positions 1–3 (left half).  
   - **Example**: Trajectory `H11` (Step 2): Red cards at 1 (R17) and 2 (R88) → R17 moves to 3, R88 stays at 2.  
   - **Unresolved Case**: When red cards are at positions 2–3 (e.g., Step 3), the rule appears to swap the left red card with position 1, but this may depend on specific card positions.  

**Unresolved Cases:**  
- **K1 (Blue) - SPLIT**: No observations for this case.  
- **K2 (Green) - BOTH_LEFT or SPLIT**: No observations.  
- **K3 (Red) - BOTH_RIGHT or SPLIT**: No observations.  

**Notes:**  
- The rules are derived from observed transitions in `H11`.  
- The same key and case always use the same rearrangement rule (per problem constraints).  
- Ambiguity exists for K3's rule when red cards are in positions 2–3 (Step 3). Further evidence is needed to confirm consistency.  

**Citations:**  
- Trajectory `H11` (Steps 1–4) provides the basis for these rules.  
- Terminal reward `0` indicates the goal was not achieved within the budget.
