---
name: state-prediction-tk02-h19
description: |
  Skill: Valve Action Rules from Observed Trajectory H19 with Delta Application Delegation
---

### Skill: Valve Action Rules from Observed Trajectory H19 with Delta Application Delegation

**Supported Rules:**
1. **V1 (A-B comparison):**  
   - **EQUAL** (A = B): Delta = [**+1, 0, 0, -1**]  
     *(Observed in step 1: [6,6,9,5] → [7,6,9,4])*  
   - **LOW** (A < B): Delta = [**+1, 0, 0, 0**]  
     *(Observed in step 5: [6,7,11,5] → [7,7,11,5])*  

2. **V2 (B-C comparison):**  
   - **LOW** (B < C): Delta = [**-1, +1, 0, +1**]  
     *(Observed in step 2: [7,6,9,4] → [6,7,9,5])*  

3. **V3 (C-D comparison):**  
   - **HIGH** (C > D): Delta = [**0, 0, +1, 0**]  
     *(Observed in steps 3–4: [6,7,9,5] → [6,7,10,5] → [6,7,11,5])*  

**Unresolved Cases:**  
- V1 behavior when A > B (HIGH).  
- V2 behavior when B = C (EQUAL) or B > C (HIGH).  
- V3 behavior when C = D (EQUAL) or C < D (LOW).  

**Evidence:**  
- Trajectory H19 confirms the above deltas for the observed comparison cases.  
- No evidence contradicts these rules, but alternative explanations remain for untested cases.  

## Workflow
1. Identify the specified valve (V1, V2, or V3) and current water levels [A, B, C, D]  
2. Compare the connected tanks based on the valve:  
   - V1: Compare A vs B  
   - V2: Compare B vs C  
   - V3: Compare C vs D  
3. Determine the comparison case (HIGH, EQUAL, LOW)  
4. Retrieve the delta vector for the valve and comparison case from the predefined rules  
5. [reuse skill: valve-delta-application | when: valve and comparison case match | provides: updated water levels]  
6. Clamp any resulting negative values to zero (handled by valve-delta-application)  

## Verification
- Confirm the comparison case matches the valve's connected tanks  
- Verify the delta vector was applied correctly to all four tanks using valve-delta-application  
- Ensure negative levels are clamped to zero (handled by valve-delta-application)  

## Constraints / Guardrails
- Only one valve can be active at a time  
- Delta vectors must be predefined for all comparison cases (only supported cases are implemented)  
- Negative tank levels are not allowed (clamped to zero by valve-delta-application)  

## Output
Updated water levels [A', B', C', D'] after applying the delta vector and clamping negatives (via valve-delta-application)
