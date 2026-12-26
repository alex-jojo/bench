---
name: state-prediction-tk11-h18
description: |
  Skill: Valve Action Rules Based on Tank Comparisons (Delegated Delta Application)
---

### Skill: Valve Action Rules Based on Tank Comparisons (Delegated Delta Application)

**Supported Rules:**  
- **V1 (A vs B):** If A > B (HIGH), increase B by 1.  
- **V2 (B vs C):** If B > C (HIGH), decrease D by 1.  
- **V3 (C vs D):** If C > D (HIGH), decrease B and C by 1.  

**Observations:**  
- These rules are confirmed by **trajectory H18**, where:  
  - V2 (B=6 > C=5) reduced D by 1 (step 1).  
  - V3 (C=5 > D=1) reduced B and C by 1 (step 2).  
  - V2 (B=5 > C=4) reduced D by 1 (step 3).  
  - V3 (C=4 > D=0) reduced B and C by 1 (step 4).  
  - V1 (A=8 > B=4) increased B by 1 (step 6).  

**Unresolved Cases:**  
- **EQUAL** or **LOW** comparisons (e.g., B ≤ C for V2) are untested in this trajectory.  
- No evidence rules out alternative behaviors for these cases.  

**Note:** This skill applies only to the observed HIGH cases. Other scenarios require further testing.

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)  
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)  
3. Select the predefined delta vector for the valve-case combination:  
   - V1-HIGH: [0, +1, 0, 0]  
   - V2-HIGH: [0, 0, 0, -1]  
   - V3-HIGH: [0, -1, -1, 0]  
4. [reuse skill: valve-comparison-delta-application | when: valve opened and comparison case determined | provides: apply delta vector with clamping]  
5. Clamp any negative tank levels to zero (delegated to shared skill)  

## Verification
- Confirm the delta vector matches the valve-case combination (e.g., V2-HIGH: [0, 0, 0, -1])  
- Ensure all tank levels are nonnegative after application (validated by shared skill)  
- Verify the change aligns with the valve's documented behavior  

## Constraints / Guardrails
- Requires predefined delta vectors for HIGH cases (e.g., V1-HIGH: [0, +1, 0, 0])  
- Does not handle unobserved or conflicting cases  
- Assumes comparison cases are already determined  
- Relies on shared skill for clamping and delta application  

## Output
Updated water levels [A', B', C', D'] after applying the delta vector with clamping (via shared skill)
