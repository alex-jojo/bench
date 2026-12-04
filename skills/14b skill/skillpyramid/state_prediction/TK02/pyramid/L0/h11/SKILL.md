---
name: state-prediction-tk02-h11
description: |
  Provisional Skill: Valve Action Patterns from Trajectory H11
---

### Provisional Skill: Valve Action Patterns from Trajectory H11

**Observed Rules:**
1. **V3 (C-D) - EQUAL**: When C and D are equal, opening V3 results in **[A-1, B-1, C+1, D+0]**.  
   *Evidence*: Step 1 of H11: [4,4,10,10] → [3,3,11,10].

2. **V3 (C-D) - HIGH**: When C > D, opening V3 results in **[A+0, B+0, C+1, D+0]**.  
   *Evidence*: Step 2 of H11: [3,3,11,10] → [3,3,12,10].

3. **V1 (A-B) - EQUAL**: When A = B, opening V1 results in **[A+1, B+0, C+0, D-1]**.  
   *Evidence*: Step 3 of H11: [3,3,12,10] → [4,3,12,9].

4. **V2 (B-C) - LOW**: When B < C, opening V2 results in **[A-1, B+1, C+0, D+1]**.  
   *Evidence*: Step 4 of H11: [4,3,12,9] → [3,4,12,10].

**Applicability:**  
These patterns apply to the specific comparison states observed in H11. For example, V3’s EQUAL case (C=D) triggers a decrease in A/B and increase in C, while its HIGH case (C>D) only increases C. Similarly, V1 and V2 changes are tied to their respective comparison states.

**Unresolved Cases:**  
- No evidence for V1/V2/V3 in other comparison states (e.g., V1 when A > B, V2 when B = C).  
- No evidence for V3 in the LOW case (C < D).  
- The observed patterns may not be universal; further testing is required to confirm or refute them.  

**Conclusion:**  
The trajectory supports specific valve action rules for the observed comparison states but does not rule out alternative behaviors for untested cases.
