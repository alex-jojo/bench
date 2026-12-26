---
name: state-prediction-q04-h02
description: |
  Handles K2 (G) in BOTH_RIGHT and delegates SPLIT cases to the shared skill for color relocation
---

### Skill: 
- **K2 (G):** When both G cards are in the right half (positions 4-6), move the right G to position 1 and the left G to position 5.  
- **K3 (B):** [reuse skill: split-case-right-to-left | when: K3 (B) in SPLIT | provides: move right B to left half]  
- **K1 (R):** [reuse skill: split-case-right-to-left | when: K1 (R) in SPLIT | provides: move right R to left half]  
- **Unresolved cases:** Rules for BOTH_LEFT configurations for any key are not tested in this instance. Other SPLIT scenarios or different positions may require further observation.  

### Observations:  
- **Trajectory H02** demonstrates that pressing K2 (G) when both G cards are in the right half swaps them to positions 1 and 5. Pressing K3 (B) or K1 (R) in SPLIT cases delegates to the shared skill for left-half relocation.  
- **Evidence confirms** consistent behavior for SPLIT cases via the shared skill, as observed in steps 2 and 4 for K3.  
- **Untested possibilities** include how keys behave when both cards are in the left half (BOTH_LEFT) or other SPLIT configurations (e.g., different positions).  

### Applicability:  
These rules apply to the observed cases in H02. Future tasks must verify their validity in new scenarios.
