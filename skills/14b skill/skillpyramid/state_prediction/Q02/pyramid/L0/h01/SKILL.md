---
name: state-prediction-q02-h01
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Supported Rules:**
- **K1 (B) - BOTH_LEFT**: Swap positions 2 and 5.  
  *(Observed in H01 step 1: B cards in positions 1 and 3 → G79 (pos 2) and G68 (pos 5) swapped.)*

- **K2 (G) - SPLIT**: Swap positions 3 and 6.  
  *(Observed in H01 steps 2 and 5: G cards in positions 2 and 5 (step 2) or 2 and 6 (step 5) → positions 3 and 6 swapped.)*

- **K3 (R) - SPLIT**: Rotate positions 4 → 5 → 6 clockwise.  
  *(Observed in H01 steps 3 and 4: R cards in positions 3 and 4 (step 3) or 3 and 6 (step 4) → positions 4, 5, 6 cycled.)*

**Unresolved Cases:**  
- No evidence for K1 (B) with BOTH_RIGHT or SPLIT.  
- No evidence for K2 (G) with BOTH_LEFT or BOTH_RIGHT.  
- No evidence for K3 (R) with BOTH_LEFT or BOTH_RIGHT.  

**Applicability:**  
Apply the above rules when the corresponding key is pressed and the branch (BOTH_LEFT, SPLIT, BOTH_RIGHT) matches the observed card positions. Unresolved cases should be treated as unknown until further evidence is available.  

**Trajectory Evidence:**  
- H01 steps 1–5 confirm the rules for K1 (BOTH_LEFT), K2 (SPLIT), and K3 (SPLIT).
