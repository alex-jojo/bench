---
name: state-prediction-q06-h07
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**

1. **K2 (B) - BOTH_RIGHT**  
   - *Action:* Swap positions 2 and 6.  
   - *Evidence:* Trajectory H07, Step 1. Before: `[R17, G5, R26, B53, B51, G4]` → After: `[R17, G4, R26, B53, B51, G5]`.  

2. **K3 (R) - BOTH_LEFT**  
   - *Action:* Swap positions 1 and 5.  
   - *Evidence:* Trajectory H07, Step 2. Before: `[R17, G4, R26, B53, B51, G5]` → After: `[B51, G4, R26, B53, R17, G5]`.  

3. **K3 (R) - SPLIT**  
   - *Action:* Rotate the queue left by 1 (position 6 → 1, others shift right).  
   - *Evidence:* Trajectory H07, Step 3. Before: `[B51, G4, R26, B53, R17, G5]` → After: `[G5, B51, G4, R26, B53, R17]`.  

4. **K1 (G) - BOTH_LEFT**  
   - *Action:* Swap positions 2 and 3, and swap positions 5 and 6.  
   - *Evidence:* Trajectory H07, Step 4. Before: `[G5, B51, G4, R26, B53, R17]` → After: `[G5, G4, R26, B53, R17, B51]`.  

**Applicability:**  
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key.  
- No conflicting evidence in the trajectory; all steps align with the derived rules.  

**Unresolved Cases:**  
- No other branches (e.g., K1/SPLIT, K2/SPLIT) are tested in this trajectory. Alternative explanations for unobserved cases remain possible.  

**Terminal Outcome:**  
- The goal state was reached with reward 1, confirming the rules' correctness for this instance.
