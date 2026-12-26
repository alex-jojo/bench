---
name: valve-impact-rules-framework
description: |
  A high-level framework for determining valve behavior based on tank comparisons, applying deterministic effects and clamping logic to simulate water level changes.
---

# Valve Impact Rules Framework  

## Purpose  
Provide a general structure for analyzing valve effects based on tank comparisons, applying deterministic changes to assigned tanks, and ensuring nonnegative values through clamping.  

## When to Use  
When modeling valve behavior in systems with tank-level comparisons (HIGH, EQUAL, LOW) and requiring deterministic, simultaneous changes to assigned tanks.  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D] (nonnegative integers)  
- Valve to analyze (V1, V2, or V3)  
- Comparison result between assigned tanks (HIGH, EQUAL, LOW)  

## Workflow  
1. **Compare assigned tanks**: Determine the relationship (HIGH, EQUAL, LOW) between the tanks affected by the valve.  
2. **Apply valve effect**: Execute the corresponding tank level changes based on the comparison result (e.g., V1 HIGH → B-1, C+1).  
3. **Clamp values**: Ensure all tank levels remain nonnegative after applying changes.  

## Verification  
- Confirm tank levels are nonnegative after applying changes.  
- Validate that valve effects align with observed trajectories (e.g., V1 EQUAL → A+1, B+1, D-1).  

## Constraints / Guardrails  
- Only the specified valve's assigned tanks are modified.  
- Changes are applied simultaneously, not sequentially.  
- Negative tank levels are clamped to zero.  
- Unobserved comparison cases (e.g., V3 EQUAL) are not defined.  

## Output  
Modified tank levels [A, B, C, D] after applying the valve's effect based on the comparison.  

---  
**Decomposed Skills**:  
- **valve-impact-rules**: Implements the canonical rules for valve effects.  
- **valve-impact-rule-inference**: Applies the framework to infer specific valve behaviors.  
- **state-prediction-tk07-h02/h03**: Uses the framework to model trajectories with partial rule coverage.
