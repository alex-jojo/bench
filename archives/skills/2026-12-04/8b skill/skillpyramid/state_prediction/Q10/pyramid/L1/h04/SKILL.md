---
name: state-prediction-q10-h04
description: |
  Key Press Effects Based on Card Arrangement (reusing position-based-card-rearrangement)
---

### Provisional Skill: Key Press Effects Based on Card Arrangement

**Supported Rules:**  
1. **K1 (Green):** Trigger position-based-card-rearrangement for color G.  
2. **K2 (Blue):** Trigger position-based-card-rearrangement for color B.  
3. **K3 (Red):** Trigger position-based-card-rearrangement for color R.  

**Applicability:**  
These rules apply when the target color has exactly two cards in the queue. The position-based-card-rearrangement skill handles all cases (BOTH_LEFT, BOTH_RIGHT, SPLIT) consistently.  

**Unresolved Cases:**  
- The atomic skill assumes consistent behavior for the same key-case pair, but edge cases (e.g., split arrangements) may require further validation.  

**Trajectory ID:** H04  
**Observations:**  
- Pressing K1, K2, or K3 initiates position-based swaps as defined in position-based-card-rearrangement.  
- The terminal reward of 0 indicates the goal was not achieved within the budget, but intermediate steps show valid individual actions.  

**Conclusion:**  
The skill delegates to the atomic position-based-card-rearrangement skill, ensuring standardized behavior for all color-key combinations.  

[reuse skill: position-based-card-rearrangement | when: color-specific position cases | provides: position-dependent card swaps]
