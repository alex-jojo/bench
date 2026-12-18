---
name: state-prediction-tk10-h14
description: |
  Skill: Valve Rule Inference from Trajectory Observations with Delta Vector Reuse
---

### Skill: Valve Rule Inference from Trajectory Observations

**Supported Rules:**
- **V1 (A & B):**  
  - **LOW (A < B):** `[0, -1, 0, +1]`  
    *Example:* Step 1: A=8, B=10 → B decreases by 1, D increases by 1.  
- **V2 (B & C):**  
  - **HIGH (B > C):** `[-1, -1, 0, -1]`  
    *Example:* Step 4: B=11, C=4 → B and D decrease by 1, A decreases by 1.  
- **V3 (C & D):**  
  - **HIGH (C > D):** `[0, +1, -1, 0]`  
    *Example:* Step 2: C=6, D=4 → B increases by 1, C decreases by 1.  
  - **EQUAL (C == D):** `[0, 0, 0, -1]`  
    *Example:* Step 5: C=3, D=3 → D decreases by 1.  

**Unresolved Cases:**  
- **V1:** Rules for EQUAL (A == B) and HIGH (A > B) are untested.  
- **V2:** Rules for EQUAL (B == C) and LOW (B < C) are untested.  
- **V3:** Rules for LOW (C < D) are untested.  

**Observations:**  
- The trajectory shows the valve actions and resulting state changes, but the final state `[10,13,2,2]` does not match the goal `[10,11,3,3]`, leading to a reward of 0.  
- All rule applications are consistent with the observed steps, but no evidence exists for other comparison cases.  

**Key Takeaway:**  
The rules for the specified cases are validated by the trajectory, but other scenarios remain untested. Future tasks should prioritize testing these unresolved cases.

## Workflow
1. Identify the specified valve (V1, V2, V3) and comparison case (HIGH/EQUAL/LOW) from the before state.  
2. Retrieve the delta vector for the valve-comparison pair using the rules:  
   - V1 LOW: `[0, -1, 0, +1]`  
   - V2 HIGH: `[-1, -1, 0, -1]`  
   - V3 HIGH: `[0, +1, -1, 0]`  
   - V3 EQUAL: `[0, 0, 0, -1]`  
3. [reuse skill: delta-vector-application | when: delta application required | provides: parallel tank updates with clamping]  
4. Verify the resulting state matches the goal or transition evidence.  

## Constraints / Guardrails
- Delta vectors must be explicitly defined for each valve-comparison pair.  
- Applies to all four tanks regardless of valve connections.  
- No partial updates; all deltas are applied at once.  
- Reuse delta-vector-application for parallel updates and clamping.  

## Output
- New state [A', B', C', D'] with updated levels after delta application.
