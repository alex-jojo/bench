---
name: state-prediction-tk04-h10
description: |
  Skill: Valve Action Effects from Trajectory H10
---

# Skill: Valve Action Effects from Trajectory H10

**Supported Rules:**
- **V1 (A-B):** When A is LOW compared to B (A < B), opening V1 increases B by +1.  
  - Observed in steps 2-4 of H10: A=5, B=8→9→10→11 while A remains unchanged.  
- **V2 (B-C):** When B and C are EQUAL (B = C), opening V2 increases both B and C by +1.  
  - Observed in step 1 of H10: B=7, C=7 → B=8, C=8 after V2.  

**Applicability:**  
- These rules apply to the comparison states and valve actions explicitly tested in H10.  

**Unresolved Cases:**  
- V1 behavior when A is HIGH (A > B) or EQUAL (A = B) to B.  
- V2 behavior when B is HIGH (B > C) or LOW (B < C) compared to C.  
- V3 (C-D) effects are untested in this trajectory.  

**Evidence:**  
- Trajectory H10 confirms the rules above. Other possibilities remain untested and require further observation.

## Workflow
1. [reuse skill: tank-comparison-based-valve-effect | when: valve action triggered | provides: comparison state (HIGH/LOW/EQUAL) for valve-connected tanks]
2. For V1 (A-B): If comparison state is LOW (A < B), increase B by +1.  
3. For V2 (B-C): If comparison state is EQUAL (B = C), increase both B and C by +1.  
4. Apply changes to all four tanks, clamping negative levels to 0

## Verification
Confirm that changes match expected patterns for observed comparison states (e.g., V1 increases B by +1 when A < B, V2 increases B/C by +1 when B = C)

## Constraints / Guardrails
- Only the specified valve is active (others remain closed)
- Changes are applied only for comparison states explicitly tested in H10
- Negative tank levels are clamped to 0 after applying changes
