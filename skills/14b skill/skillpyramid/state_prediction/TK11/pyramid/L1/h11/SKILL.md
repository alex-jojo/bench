---
name: state-prediction-tk11-h11
description: |
  Provisional Skill for Valve Actions with Delta Application Reuse
---

### Provisional Skill for Valve Actions with Delta Application Reuse

**Observed Rules:**
1. **V1 (A-B):**
   - **EQUAL (A=B):** Delta [-1, +1, 0, 0]  
     *Observed in H11 step 1: [5,5,9,2] → [4,6,9,2].*
   - **LOW (A < B):** Delta [+1, -1, 0, +1]  
     *Observed in H11 step 3: [4,5,8,2] → [5,4,8,3].*

2. **V3 (C-D):**
   - **HIGH (C > D):** Delta [0, -1, -1, 0]  
     *Observed in H11 step 2: [4,6,9,2] → [4,5,8,2].*

3. **V2 (B-C):**
   - **LOW (B < C):** Delta [0, -1, 0, +1]  
     *Observed in H11 step 4: [5,4,8,3] → [5,3,8,4].*

**Unresolved Cases:**
- **V1 (A-B):** No evidence for **HIGH (A > B)** or other side effects (e.g., changes to C/D).
- **V2 (B-C):** No evidence for **EQUAL (B=C)** or **HIGH (B > C)**.
- **V3 (C-D):** No evidence for **EQUAL (C=D)** or **LOW (C < D)**.

**Key Insight:**  
Valve actions may affect non-connected tanks (e.g., V1 altering D). These rules apply only to the observed cases in **H11**. Other scenarios remain untested and require further validation.

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the valve-case specific delta vector from observed rules
4. [reuse skill: valve-comparison-delta-application | when: valve-case identified | provides: updated water levels with clamping]
5. Confirm the resulting levels match expected behavior for the valve-case combination

## Verification
- Confirm the delta vector matches the valve-case combination
- Ensure the reuse reference is correctly called with the identified delta vector
- Verify the output levels align with the valve's documented behavior

## Constraints / Guardrails
- Requires predefined delta vectors for specific valve-case combinations
- Assumes comparison cases are already determined
- Does not handle unobserved or conflicting cases

## Output
Updated water levels [A', B', C', D'] after applying the valve-case specific delta vector via reuse
