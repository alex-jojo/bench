---
name: state-prediction-tk07-h05
description: |
  Predicts tank level changes for specific valve actions (V1, V2, V3) based on comparison states (HIGH/EQUAL/LOW) between assigned tanks, with anomalies noted for untested cases.
---

# State Prediction for Valve Actions (H05)

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## When to Use
When simulating the effect of opening V1, V2, or V3 under specific tank level conditions, particularly for cases where A=B, B>C, or C<D.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D (nonnegative integers)
- Specified valve (V1, V2, or V3)

## Workflow
1. **Evaluate Comparison State**  
   [reuse skill: valve-comparison-state-evaluator | when: valve action triggered | provides: comparison state (HIGH/EQUAL/LOW)]  
   - For V1 (A-B): Use the shared evaluator to determine if A is HIGH, EQUAL, or LOW relative to B.  
   - For V2 (B-C): Use the shared evaluator to determine if B is HIGH, EQUAL, or LOW relative to C.  
   - For V3 (C-D): Use the shared evaluator to determine if C is HIGH, EQUAL, or LOW relative to D.  

2. **Apply Valve-Specific Rules**  
   - **V1 (A-B):**  
     - If comparison state is EQUAL: Increase both A and B by 1.  
   - **V2 (B-C):**  
     - If comparison state is HIGH (B > C): Decrease C by 1.  
   - **V3 (C-D):**  
     - If comparison state is LOW (C < D): Decrease B by 1 (anomalous behavior, not aligned with valve assignment rules).  

3. **Clamp Negative Values**  
   - If any tank level would drop below zero, set it to 0.  

4. **Return Updated Levels**  
   - Output the new levels for all four tanks after applying changes.  

## Verification
- Confirm that the comparison state is evaluated using the shared `valve-comparison-state-evaluator` skill.  
- Validate that changes (e.g., +1/-1) are applied simultaneously across all tanks.  
- Ensure negative levels are clamped to 0.  

## Constraints / Guardrails
- The anomalous V3 behavior (affecting B when C < D) is explicitly noted and not generalized.  
- Only the specified valve is activated; other valves remain inactive.  
- Untested scenarios (e.g., V3 with C = D or C > D) are not covered.  

## Output
- Updated water levels in tanks A, B, C, D after applying the valve action, with anomalies documented.
