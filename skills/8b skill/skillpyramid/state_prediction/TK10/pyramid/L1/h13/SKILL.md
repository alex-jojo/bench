---
name: state-prediction-tk10-h13
description: |
  Skill: Valve Rules and Observations from Trajectory H13 with Delta Vector Reuse
---

### Skill: Valve Rules and Observations from Trajectory H13

**Supported Rules:**
1. **Valve V2 (B and C):**  
   - **Comparison Case: HIGH (B > C)**  
     - **Delta Vector:** `[1, -1, 0, -1]`  
   - **Comparison Case: EQUAL (B == C)**  
     - **Delta Vector:** `[0, 0, 0, 0]`  
   - **Comparison Case: LOW (B < C)**  
     - **Delta Vector:** `[0, 0, 0, -1]`  

2. **Valve V3 (C and D):**  
   - **Comparison Case: HIGH (C > D)**  
     - **Delta Vector:** `[0, 0, 1, -1]`  
   - **Comparison Case: EQUAL (C == D)**  
     - **Delta Vector:** `[0, 0, 0, 0]`  
   - **Comparison Case: LOW (C < D)**  
     - **Delta Vector:** `[0, 0, 0, -1]`  

3. **Valve V1 (A and B):**  
   - **Comparison Case: HIGH (A > B)**  
     - **Delta Vector:** `[1, -1, 0, 0]` (with note on variability)  
   - **Comparison Case: EQUAL (A == B)**  
     - **Delta Vector:** `[0, 0, 0, 0]`  
   - **Comparison Case: LOW (A < B)**  
     - **Delta Vector:** `[0, 1, 0, 0]`  

**Observations:**  
- Trajectory H13 confirms rules for V2 and V3 but highlights ambiguity in V1's behavior.  
- The delta for V1 in HIGH cases may depend on additional factors (e.g., tank states beyond the connected pair).  

**Untested Possibilities:**  
- Could V1's delta depend on the state of tanks C or D?  
- Might the delta for V1 vary based on the budget or steps taken?  

**Note:** This skill applies to V2 and V3 with confidence but requires further validation for V1.

## Workflow
1. [reuse skill: delta-vector-application | when: valve and comparison case determined | provides: delta vector application]  
2. Determine the valve (V1, V2, or V3) and comparison case (HIGH/EQUAL/LOW) based on current tank levels.  
3. Pass the valve and comparison case to `delta-vector-application` to apply the corresponding delta vector.  

## Verification
- Confirm delta-vector-application handles parallel updates and clamping.  
- Validate that V2 and V3 deltas match documented examples.  
- Ensure V1's delta variability is noted in constraints.  

## Constraints / Guardrails
- Delta-vector-application must be available for all valve-comparison pairs.  
- V1's delta may require additional context for accuracy.  
- All tank levels clamped to zero if negative.
