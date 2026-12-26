---
name: state-prediction-tk11-h07
description: |
  Skill: Valve Action Effects from Trajectory H07 with Delta Reuse
---

### Skill: Valve Action Effects from Trajectory H07

**Observed Rules:**
- **V2 (B-C) HIGH (B > C):** Decreases D by 1.  
  *Evidence:* Steps 2 and 3 (H07) show D drops by 1 when V2 is opened in HIGH comparison cases.  
- **V1 (A-B) LOW (A < B):** Increases A by 1, decreases B by 1, increases D by 1.  
  *Evidence:* Step 1 (H07) shows this delta vector after V1 is opened.  
- **V3 (C-D) LOW (C < D):** Increases B by 1.  
  *Evidence:* Step 4 (H07) shows B increases by 1 when V3 is opened in LOW comparison.  

**Unresolved Cases:**  
- The effect of V1 and V3 in other comparison cases (e.g., EQUAL, HIGH) is untested.  
- The observed V3 delta (B+1) may not generalize beyond this single example.  

**Applicability:**  
These rules apply to the observed conditions in H07 but require further validation for universality.

## Workflow
1. Identify the valve's assigned tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the assigned tanks to determine the case (HIGH, LOW, EQUAL)
3. Retrieve the delta vector for the valve-case combination from observed rules
4. [reuse skill: valve-comparison-delta-application | when: applying delta | provides: updated water levels with clamping]

## Verification
- Confirm the delta vector matches the valve-case combination from observed rules
- Ensure the shared skill correctly applies clamping to all tank levels
- Verify the change aligns with the valve's documented behavior in H07

## Constraints / Guardrails
- Requires predefined delta vectors for the specific valve-case combinations observed in H07
- Does not handle unobserved or conflicting cases
- Assumes comparison cases are already determined
- Delta vectors are specific to H07's trajectory and may not generalize

## Output
Updated water levels [A', B', C', D'] after applying the delta vector through the shared mechanism
