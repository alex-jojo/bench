---
name: state-prediction-tk07-h03
description: |
  Skill: Valve Behavior Inference from Trajectory H03
---

```markdown
# Skill: Valve Behavior Inference from Trajectory H03

## Supported Rules
1. **V2 (B and C):**  
   - **When B > C (HIGH):** Decrease C by 1.  
     *Observed in steps 2–4 (before [10,9], [10,8], [10,7] → after [10,8], [10,7], [10,6]).*

2. **V3 (C and D):**  
   - **When C = D (EQUAL):** Increase C by 1.  
     *Observed in step 1 (before [8,8] → after [9,8]).*  
   - **When C < D (LOW):** No change to C or D.  
     *Observed in step 5 (before [6,8] → after [6,8]).*

3. **V1 (A and B):**  
   - **When A < B (LOW):** Decrease B by 1.  
     *Observed in step 7 (before [2,9] → after [2,8]).*

## Unresolved Cases
- **EQUAL comparisons for all valves:** No evidence in trajectory H03.  
- **HIGH comparisons for V1, V2, V3:** No observed cases in the provided steps.  
- **V3 when C > D (HIGH):** No data to infer behavior.

## Key Observations
- Trajectory H03 successfully reaches the goal [2,8,5,8] via V1, V2, and V3 actions.  
- Valve effects are deterministic per comparison type, but incomplete coverage exists for all possible cases.  
- The final step (V1) confirms the rule for A < B (LOW) by reducing B to 8.  
```
