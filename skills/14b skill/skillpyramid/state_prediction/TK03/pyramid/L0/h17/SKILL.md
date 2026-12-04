---
name: state-prediction-tk03-h17
description: |
  Skill: Valve Action Effects Based on Comparison States
---

### Skill: Valve Action Effects Based on Comparison States

**Observed Rules:**
1. **V1 (A-B)**: When A < B (LOW), B increases by **+1** and D decreases by **-1**.  
   - *Evidence*: Trajectory H17 steps 1 and 4.  
2. **V2 (B-C)**: When B > C (HIGH), D increases by **+1**.  
   - *Evidence*: Trajectory H17 steps 2, 3, and 5.  

**Unresolved Cases:**
- **V1**: Effects for A = B (EQUAL) or A > B (HIGH) are untested.  
- **V2**: Effects for B < C (LOW) or B = C (EQUAL) are untested.  
- **V3**: No actions involving V3 were observed in this trajectory.  

**Applicability:**  
- Apply the observed changes for V1 (LOW) and V2 (HIGH) when their respective comparisons match.  
- Avoid assuming effects for untested comparison states (e.g., V1 in HIGH, V2 in LOW).  

**Trajectory Context:**  
- Trajectory H17 demonstrates consistent application of the observed rules but did not reach the goal, indicating the rules are correct for the tested cases but may require additional steps for full task completion.  

**Note:** A single trajectory cannot confirm or refute rules for untested scenarios (e.g., V1 in HIGH). Alternative explanations for unobserved cases remain possible.
