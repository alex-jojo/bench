---
name: state-prediction-tk07-h05
description: |
  Deduces valve rules from trajectory evidence and delegates delta application to shared skill
---

### Skill: Valve Rule Deduction from Trajectory Evidence

**Rules Supported by Trajectory H05:**

1. **Valve V1 (A & B):**  
   - **Comparison Case: EQUAL (A = B)**  
     - **Delta Vector:** `[+1, +1, 0, -1]`  
     - **Observation:** In step 1, opening V1 when A=B=2 led to A=3, B=3, and D=4 (from 5). This matches the delta vector, assuming D's decrease is an unexplained side effect or a mistake in the problem.  

2. **Valve V2 (B & C):**  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[0, 0, -1, 0]`  
     - **Observation:** In steps 2 and 4, opening V2 when B > C (e.g., B=3 > C=2, then B=2 > C=1) reduced C by 1 each time, consistent with the delta vector.  

3. **Valve V3 (C & D):**  
   - **Comparison Case: LOW (C < D)**  
     - **Delta Vector:** `[0, -1, 0, 0]`  
     - **Observation:** In step 3, opening V3 when C=1 < D=4 caused B to decrease by 1 (from 3 to 2). This contradicts the valve's assigned tanks (C & D) but aligns with the observed change.  

**Unresolved Cases:**  
- **Valve V1's effect on D:** The delta vector for V1 includes a -1 for D, which is not part of its assigned tanks (A & B). This inconsistency may stem from a problem error or an unaccounted rule.  
- **Valve V3's effect on B:** The delta vector for V3 includes a -1 for B, which is not part of its assigned tanks (C & D). This suggests a potential flaw in the problem setup or an untested rule.  

**Conclusion:**  
The trajectory evidence supports the above rules for V2 and V1 (with caveats). For V3, the observed change implies an untested rule or error. Future tasks should prioritize validating these rules against additional trajectories.

[reuse skill: valve-delta-application | when: valve-comparison-case-determined | provides: delta-vector-application]

### Workflow
1. **Analyze Trajectory Evidence:**  
   - Identify valve operations and resulting tank level changes.  
   - Determine comparison cases (HIGH/EQUAL/LOW) based on valve-connected tank pairs.  

2. **Map to Delta Vectors:**  
   - Assign predefined delta vectors to each valve-comparison case pair (e.g., V1-EQUAL → `[+1, +1, 0, -1]`).  

3. **Delegate Delta Application:**  
   - Trigger `[reuse skill: valve-delta-application]` with the determined valve, comparison case, and delta vector.  
   - Ensure all four tanks (A, B, C, D) receive simultaneous updates with clamping to zero for negative values.  

### Verification
- Confirm that delta vectors are correctly mapped to valve-comparison cases.  
- Validate that the shared skill applies deltas to all four tanks simultaneously.  
- Ensure negative values are clamped to zero as specified.  

### Constraints / Guardrails
- Only use predefined delta vectors for known valve-comparison cases.  
- Do not apply deltas outside the scope of the shared skill's responsibility.  
- Maintain task-specific logic for determining comparison cases and selecting vectors.
