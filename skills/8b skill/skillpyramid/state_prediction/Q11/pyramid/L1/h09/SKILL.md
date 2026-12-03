---
name: state-prediction-q11-h09
description: |
  Skill: Card Rearrangement Rules Based on Color and Position with Reuse
---

### Skill: Card Rearrangement Rules Based on Color and Position with Reuse

**Supported Rules:**

1. **K1 (Red - R):**  
   - **Split (one in left, one in right):** [reuse skill: color-position-swap | when: split | provides: move right card to left half]  
   - **Both in left half:** [reuse skill: color-position-swap | when: both_left | provides: move both to right half]  

2. **K2 (Green - G):**  
   - **Both in same half (left or right):** [reuse skill: color-position-swap | when: both_left | provides: move both to opposite half]  
   - **Both in right half:** [reuse skill: color-position-swap | when: both_right | provides: move both to opposite half]  

3. **K3 (Blue - B):**  
   - **Split (one in left, one in right):** [reuse skill: color-position-swap | when: split | provides: move right card to left half]  
   - **Both in left half:** [reuse skill: color-position-swap | when: both_left | provides: move both to right half]  

**Applicability:**  
These rules apply to the observed cases in the trajectory. For instance, K2's rule was tested when both G cards were in the same half, and K3's rules were validated for split and both-left scenarios.  

**Unresolved Cases:**  
- **K1 when both in right half:** No evidence is provided for this scenario.  
- **K3 when both in right half:** Not tested in the trajectory.  
- **K2 when split:** The trajectory does not include a case where both G cards are split, so the effect is unknown.  

**Citations:**  
- Trajectory H09 steps 1–7 demonstrate the rules for K1, K2, and K3.  
- The terminal reward confirms the goal was achieved, validating the cumulative effect of the steps.  

**Note:** These rules are provisional and apply only to the observed cases. Further testing is required for unresolved scenarios.
