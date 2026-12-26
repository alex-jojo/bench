---
name: state-prediction-tk07-h18
description: |
  Skill: Valve Action Rules from Observed Trajectory H18
---

### Skill: Valve Action Rules from Observed Trajectory H18

**Supported Rules:**
1. **V1 (A-B Valve):**
   - **EQUAL (A=B):** `[+1, +1, 0, -1]`  
     *(Observed in step 1: A=4, B=4 → A and B increase, D decreases.)*
   - **HIGH (A > B):** `[0, -1, +1, 0]`  
     *(Observed in steps 4 and 5: A > B → B decreases, C increases.)*

2. **V3 (C-D Valve):**
   - **HIGH (C > D):** `[+1, -1, +1, 0]`  
     *(Observed in steps 2 and 3: C > D → A increases, B decreases, C increases.)*

3. **V2 (B-C Valve):**
   - **LOW (B < C):** `[-1, +1, -1, 0]`  
     *(Observed in step 6: B=1 < C=12 → A decreases, B increases, C decreases.)*

**Applicability:**
- Rules apply when the valve's assigned tanks match the observed comparison case (e.g., V1 acts on A and B, V2 on B and C, V3 on C and D).
- **Unresolved Cases:** Other comparison cases (e.g., V1's LOW, V2's EQUAL/HIGH, V3's EQUAL/LOW) are untested in this trajectory and cannot be ruled out.

**Evidence:**
- Trajectory H18 confirms the rules above for the observed cases.
- No contradictions in the applied deltas (e.g., step 5: V1 HIGH case matches `[0,-1,1,0]` → B=2→1, C=11→12).  
- Final state `[6,2,11,3]` did not reach the goal `[6,4,10,2]`, but individual steps followed the rules.  

**Unresolved Possibilities:**
- Alternative explanations exist for untested cases (e.g., V2 might behave differently if B=C or B > C).  
- This trajectory does not confirm or refute rules for these scenarios.
