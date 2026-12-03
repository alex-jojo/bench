---
name: state-prediction-q10-h08
description: |
  Skill: Delegates position-based card rearrangement to atomic skill for color-specific key presses
---

### Skill: Color-Based Rearrangement Rules for Card Queue Manipulation

**Supported Rules:**  
1. **K3 (Red - R):**  
   - **BOTH_RIGHT** → [reuse skill: position-based-card-rearrangement | when: BOTH_RIGHT | provides: position-based rearrangement]  
   - *Example:* Initial positions [4, 6] → After K3, positions [2, 4].  

2. **K2 (Blue - B):**  
   - **SPLIT** → [reuse skill: position-based-card-rearrangement | when: SPLIT | provides: position-based rearrangement]  
   - *Example:* Before [3, 6] → After K2, positions [2, 5].  

3. **K1 (Green - G):**  
   - **BOTH_LEFT** → [reuse skill: position-based-card-rearrangement | when: BOTH_LEFT | provides: position-based rearrangement]  
   - *Example:* Before [1, 3] → After K1, positions [2, 4].  

**Applicability:**  
These rules apply to the observed cases in trajectory H08. Each key press delegates to the atomic position-based rearrangement skill for consistent behavior.  

**Unresolved Cases:**  
- **K2 (B) in BOTH_LEFT or BOTH_RIGHT:** The trajectory does not test these scenarios.  
- **K1 (G) in SPLIT:** The effect of pressing K1 when G cards are split is untested.  
- **K3 (R) in SPLIT:** The effect of pressing K3 when R cards are split is untested.  

**Evidence:**  
The trajectory demonstrates that delegating to the atomic skill enables the goal state to be achieved within the budget. The terminal reward confirms success, validating the rules for the observed cases.  

**Citation:**  
Trajectory H08 (steps 1–7) shows consistent application of the shared position-based logic. The terminal reward confirms success, validating the rules for the observed cases.
