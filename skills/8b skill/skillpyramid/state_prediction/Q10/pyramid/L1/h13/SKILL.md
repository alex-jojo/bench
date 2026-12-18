---
name: state-prediction-q10-h13
description: |
  Skill: Applies rearrangement rules for K1, K2, K3 by delegating to position-case-detection-and-rearrangement
---

### Skill: Applies Rearrangement Rules for K1, K2, K3

**Supported Rules:**  
- Delegates to `position-case-detection-and-rearrangement` for position case detection and key-specific rearrangement  
- Confirmed behavior for K1 (G) in BOTH_RIGHT cases  
- Confirmed behavior for K2 (B) in SPLIT cases  
- No observed transitions for K3 (R)  

**Observations:**  
- The trajectory achieves the goal by cycling B card positions via K2 presses, consistent with split-based swaps  
- K1’s rule for the right half is confirmed, but its behavior in other cases remains untested  
- No evidence exists for K3’s effect  

**Caveats:**  
- Rules for K2 and K1 are inferred from limited examples and may not generalize  
- Split cases for K2 show variability in movement, indicating potential untested rules  

**Trajectory Reference:**  
- **H13:** Demonstrates K1 and K2 effects, confirming their rules in specific cases  

[reuse skill: position-case-detection-and-rearrangement | when: determining card position cases | provides: BOTH_LEFT/SPLIT/BOTH_RIGHT detection and key-specific rearrangement]
