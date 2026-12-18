---
name: state-prediction-q03-h03
description: |
  Skill: Rearrangement Rules for Keys Based on Observed Trajectory
---

### Skill: Rearrangement Rules for Keys Based on Observed Trajectory

**Supported Rules:**
1. **K3 (B) - BOTH_LEFT**:  
   - **Rule**: Swap the right B card (position 3) with the card at position 5.  
   - **Applicability**: Observed in the first step of trajectory H03.  
   - **Example**: Initial state: B77 (pos3) and R54 (pos5) swapped to positions 5 and 3, respectively.  
   - **Unresolved**: No other instances of K3 in BOTH_LEFT are available to confirm generalization.

2. **K1 (G) - BOTH_RIGHT**:  
   - **Rule**: Move the left G card (position 4) to position 3, and the right G card (position 6) to position 5.  
   - **Applicability**: Observed in the second step of trajectory H03.  
   - **Example**: G8 (pos4) → pos3; G77 (pos6) → pos5.  
   - **Unresolved**: No other instances of K1 in BOTH_RIGHT are available.

3. **K1 (G) - SPLIT**:  
   - **Rule**: Move the left G card (position 3) to position 1; the right G card (position 5) remains.  
   - **Applicability**: Observed in the third step of trajectory H03.  
   - **Example**: G8 (pos3) → pos1; G77 (pos5) stays.  
   - **Unresolved**: No other instances of K1 in SPLIT are available.

4. **K2 (R) - BOTH_LEFT**:  
   - **Rule**: Shift both R cards right by one position.  
   - **Applicability**: Observed in the fourth step of trajectory H03.  
   - **Example**: R54 (pos2) → pos3; R88 (pos3) → pos4.  
   - **Unresolved**: No other instances of K2 in BOTH_LEFT are available.

**Observations:**
- The rules are derived from the single trajectory H03, which successfully reached the goal within the budget (reward=1).  
- Each rule applies to the specific case and key in the trajectory.  
- Unresolved cases (e.g., K3 in BOTH_LEFT with different initial positions) require further testing.  
- The terminal state matches the goal, confirming the rules' effectiveness in this instance.  

**Caveats:**  
- Rules are not universally applicable beyond the observed cases.  
- Alternative explanations (e.g., different rearrangement patterns) are possible but not ruled out by this data.
