---
name: state-prediction-tk10-h08
description: |
  Skill: Valve Rule Inference from Trajectory H08 with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory H08

**Supported Rules:**
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     - Δ = [ +1, 0, -1, +1 ]  
     - *Example:* Step 2 (A=5→6, B=3→3, C=4→3, D=7→8).  
   - **Untested cases (EQUAL/LOW):** No evidence in trajectory.

2. **V2 (B-C):**  
   - **EQUAL (B = C):**  
     - Δ = [ 0, -1, 0, +1 ]  
     - *Example:* Step 1 (B=4→3, D=6→7).  
   - **LOW (B < C):**  
     - Δ = [ 0, 0, 0, +1 ]  
     - *Example:* Step 7 (D=10→11).  
   - **Untested case (HIGH):** No evidence in trajectory.

3. **V3 (C-D):**  
   - **LOW (C < D):**  
     - Δ = [ 0, 0, 0, -1 ]  
     - *Example:* Step 4 (D=9→8).  
   - **Untested cases (HIGH/EQUAL):** No evidence in trajectory.

**Observations:**  
- All steps in trajectory H08 align with the derived rules.  
- **Unresolved cases:**  
  - V1's behavior when A < B (LOW).  
  - V2's behavior when B > C (HIGH).  
  - V3's behavior when C ≥ D (HIGH/EQUAL).  
  - These cases may require additional testing to confirm rules.  

**Conclusion:**  
The rules are validated for the observed cases. However, untested scenarios (e.g., V2 HIGH, V3 HIGH/EQUAL) could have alternative effects not captured here. The trajectory confirms the rules for V1-HIGH, V2-EQUAL/LOW, and V3-LOW.

## Workflow
1. Identify the specified valve (V1, V2, V3) and comparison case (HIGH/EQUAL/LOW) from the before state.  
2. Retrieve the delta vector for the valve-comparison pair from the rule table.  
3. [reuse skill: delta-vector-application | when: delta vector applied | provides: parallel tank updates]  
   - Pass valve, comparison case, and delta vector as inputs to the shared operation.  
4. Verify the resulting state matches expected behavior in the trajectory.  

## Verification
- Confirm the delta-vector-application skill was used to update all four tanks in parallel.  
- Validate levels are clamped to zero if negative.  
- Ensure the resulting state aligns with the trajectory's observed outcomes.  

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair in the rule table.  
- The shared operation handles all four tanks simultaneously; no sequential updates allowed.  
- Untested cases (e.g., V2 HIGH, V3 HIGH/EQUAL) may require additional validation.
