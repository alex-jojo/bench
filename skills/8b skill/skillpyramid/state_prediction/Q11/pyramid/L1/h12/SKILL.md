---
name: state-prediction-q11-h12
description: |
  Skill: Color-Specific Rearrangement Based on Position Cases with Reuse
---

### Skill: Color-Specific Rearrangement Based on Position Cases with Reuse

**Supported Rules:**
1. **K3 (Blue, B):**  
   [reuse skill: color-position-swap | when: SPLIT case for B | provides: position swap between halves]  
   *Example:* In step 1, B4 (position 2) and B18 (position 4) → after press, B4 moves to position 6 (right end), B18 moves to position 3 (left of right end).  

2. **K2 (Green, G):**  
   [reuse skill: color-position-swap | when: BOTH_LEFT case for G | provides: move both cards to right half]  
   *Example:* In step 4, G23 (position 1) and G43 (position 3) → after press, G23 moves to position 2, G43 moves to position 4.  

3. **K1 (Red, R):**  
   [reuse skill: color-position-swap | when: SPLIT case for R | provides: position adjustment within half]  
   *Example:* In step 6, R90 (position 2) and R21 (position 5) → after press, R90 moves to position 3, R21 remains at position 5.  

**Applicability:**  
- These rules apply when the same key and case (BOTH_LEFT, BOTH_RIGHT, SPLIT) are consistently used.  
- The terminal reward (1) confirms that these steps contribute to reaching the goal state.  

**Unresolved Cases:**  
- **BOTH_RIGHT Case:** No evidence from this trajectory.  
- **K3 (B) with BOTH_LEFT or BOTH_RIGHT:** Not observed.  
- **K1 (R) with BOTH_LEFT or BOTH_RIGHT:** Not observed.  

**Alternative Explanations:**  
- The observed effects could be interpreted as swapping positions (e.g., SPLIT for K3) or other patterns. However, the current rules are derived from the trajectory’s specific steps and cannot be generalized without further evidence.  

**Cited Trajectory:**  
- `H12` (steps 1–6) demonstrates the rules for K3 (SPLIT), K2 (BOTH_LEFT), and K1 (SPLIT).
