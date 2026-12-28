---
name: state-prediction-tk06-h15
description: |
  Skill: Valve Change Rules Inference
---

```markdown
# Skill: Valve Change Rules Inference

## Supported Rules
1. **V1 (A & B):**
   - **LOW (A < B):** Delta [-1, +1, 0, 0]  
     *Applies to step 5 (before [9,11,10,6] → after [8,12,10,6])*
   - **EQUAL (A = B):** Unconfirmed (no evidence)
   - **HIGH (A > B):** Unconfirmed (no evidence)

2. **V2 (B & C):**
   - **HIGH (B > C):** Delta [0, 0, +1, 0]  
     *Applies to step 3 (before [10,11,9,7] → after [10,11,10,6])*
   - **LOW (B < C):** Unconfirmed (no evidence)
   - **EQUAL (B = C):** Unconfirmed (no evidence)

3. **V3 (C & D):**
   - **HIGH (C > D):** Delta [0, 0, -1, +1]  
     *Applies to step 1 (before [10,9,9,8] → after [10,10,8,9])*
   - **LOW (C < D):** Delta [0, 0, 0, -1]  
     *Applies to step 2 (before [10,10,8,9] → after [10,11,8,8])*
   - **EQUAL (C = D):** Unconfirmed (no evidence)

## Unresolved Cases
- **V2 HIGH (step 4):** Delta [0, 0, 0, 0] conflicts with rule [0, 0, +1, 0].  
- **V3 HIGH (step 6):** Delta [0, 0, 0, 0] conflicts with rule [0, 0, -1, +1].  
- **V1 LOW (step 7):** Delta [0, 0, 0, 0] conflicts with rule [-1, +1, 0, 0].  

## Evidence
- **Trajectory H15** shows inconsistent outcomes for V2 HIGH, V3 HIGH, and V1 LOW, indicating possible exceptions or errors in the rule application.  
- The rules for V1 LOW and V2 HIGH are supported by at least one step, but others remain untested.  

## Conclusion
The rules for V1 LOW, V2 HIGH, and V3 HIGH are supported by observed steps, but other cases remain unverified. Further data is needed to resolve conflicts.
```
