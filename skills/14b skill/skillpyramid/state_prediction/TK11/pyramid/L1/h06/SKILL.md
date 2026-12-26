---
name: state-prediction-tk11-h06
description: |
  Skill: Valve Action Rules from Observed Trajectory (with delta application delegated)
---

### Skill: Valve Action Rules from Observed Trajectory

**Observed Rules:**
1. **V1 (A-B comparison):**  
   - *When A < B (LOW)*, the delta is **[+1, -1, 0, +1]**.  
   - *Evidence:* Step 4 of trajectory H06 (before: [3,11,7,4] → after: [4,10,7,5]).

2. **V2 (B-C comparison):**  
   - *When B > C (HIGH)*, the delta is **[0, 0, 0, -1]**.  
   - *Evidence:* Steps 1–2 of trajectory H06 (D decreases by 1 each time V2 is opened in HIGH case).

3. **V3 (C-D comparison):**  
   - *When C > D (HIGH)*, the delta is **[0, -1, -1, 0]**.  
   - *Evidence:* Steps 3 and 5 of trajectory H06 (B and C decrease by 1, D unchanged).

**Applicability:**  
- Apply the observed deltas strictly when the valve’s assigned tanks match the comparison case (e.g., V1 only when A < B).  
- Trajectory H06 confirms these rules work in the tested scenarios.  

**Workflow:**
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-case combination from observed rules
4. [reuse skill: valve-comparison-delta-application | when: valve action and comparison case are known | provides: updated water levels with clamping]

**Verification:**
- Confirm the delta vector matches the valve-case combination
- Ensure all tank levels are nonnegative after application (ensured by reused skill)
- Verify the change aligns with the valve's documented behavior

**Constraints / Guardrails:**
- Requires a predefined delta vector for the specific valve-case (provided by observed rules)
- Does not handle unobserved or conflicting cases (e.g., V2 in EQUAL or LOW)
- Assumes comparison cases are already determined
- Relies on valve-comparison-delta-application for clamping and application

**Output:**
Updated water levels [A', B', C', D'] after applying the delta vector with clamping (via reused skill)
