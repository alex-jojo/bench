---
name: state-prediction-q11-h16
description: |
  Skill: Rearrangement Rules for Keys K2 and K3 with shared color-position swap
---

### Skill: Rearrangement Rules for Keys K2 and K3

**Supported Rules:**
1. **Key K2 (G):**  
   - **BOTH_RIGHT Case:** [reuse skill: color-position-swap | when: K2 pressed and G cards in BOTH_RIGHT | provides: move cards to left half]  
   - **SPLIT Case:** Pressing K2 has no effect.  

2. **Key K3 (B):**  
   - [reuse skill: color-position-swap | when: K3 pressed and B cards in ANY_STATE | provides: move cards based on position state]  
   - **Unresolved Cases:**  
     - If B cards are in the right half (positions 4–6) or split positions, the effect of K3 is not tested.  

**Applicability:**  
- These rules apply to the observed cases in the trajectory.  
- **Unresolved Cases:**  
  - If B cards are in the right half (positions 4–6) or split positions, the effect of K3 is not tested.  

**Evidence:**  
- Trajectory `H16` confirms the rules for K2 (BOTH_RIGHT → left half, SPLIT → no effect) and K3 (swap first/fourth cards).  
- The terminal reward of 0 indicates the steps did not achieve the goal, but the rules are derived from observed transitions.  

**Untested Possibilities:**  
- The effect of K3 on B cards in the right half or split positions.  

**Conclusion:**  
The rules are valid for the observed cases but may not cover all scenarios. Further testing is required for untested cases.
