---
name: state-prediction-tk06-h15
description: |
  Skill: Valve Rule Inference Based on Comparison Cases with Delta Vector Reuse
---

### Skill: Valve Rule Inference Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **Comparison Case LOW (A < B):**  
     - **Delta Vector:** [ -1, 0, 0, 0 ]  
   - **Unresolved:** No data for EQUAL or HIGH cases.

2. **Valve V2 (B and C):**
   - **Comparison Case HIGH (B > C):**  
     - **Delta Vector:** [ 0, 0, +1, -1 ]  
   - **Unresolved:** No data for EQUAL or LOW cases.

3. **Valve V3 (C and D):**
   - **Comparison Case HIGH (C > D):**  
     - **Delta Vector:** [ 0, +1, -1, +1 ]  
   - **Comparison Case LOW (C < D):**  
     - **Delta Vector:** [ 0, +1, 0, -1 ]  
   - **Unresolved:** No data for EQUAL cases.

**Key Observations:**
- Delta vectors are now delegated to the shared `apply-delta-vector-based-on-comparison` skill for consistent application.
- **Untested Possibilities:**  
  - **EQUAL cases** for all valves remain unobserved.  
  - **Valve V3's impact on tank C** during LOW comparison shows inconsistency.  
- **Evidence Rules Out:**  
  - **Valve V2's effect on tank D** during HIGH comparison is consistently -1.  
  - **Valve V3's effect on tank B** during both HIGH and LOW cases is always +1.  

**Example Trajectory (H15):**  
- **Step 1 (V3, HIGH):** [10,9,9,8] → [10,10,8,9]  
- **Step 3 (V2, HIGH):** [10,11,8,8] → [10,11,9,7]  
- **Step 5 (V1, LOW):** [10,11,10,6] → [9,11,10,6]  

**Limitations:**  
- Rules are based on limited data.  
- Untested scenarios may yield conflicting results.  

[reuse skill: apply-delta-vector-based-on-comparison | when: valve and comparison_case determined | provides: standardized delta vector application]

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve (V1, V2, or V3) and its comparison case (HIGH/EQUAL/LOW) based on tank levels.  
2. **Trigger Shared Skill**: Call `apply-delta-vector-based-on-comparison` with the valve, before state, and comparison_case.  
   - The shared skill handles delta vector retrieval and application to all four tanks.  

## Verification
- Confirm the shared skill is invoked with correct parameters (valve, before, comparison_case).  
- Validate output matches expected rules for the valve and comparison_case.  

## Constraints / Guardrails
- Requires accurate determination of the valve and comparison_case.  
- Untested cases (e.g., EQUAL) may produce undefined results.  
- Assumes the shared skill's delta vectors are correctly defined for all scenarios.
