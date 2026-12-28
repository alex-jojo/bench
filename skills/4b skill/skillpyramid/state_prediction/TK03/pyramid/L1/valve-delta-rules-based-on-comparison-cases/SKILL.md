---
name: valve-delta-rules-based-on-comparison-cases
description: |
  Abstract skill defining the general framework for applying valve delta rules based on tank pair comparisons.
---

# Valve Delta Rules Based on Comparison Cases  

## Purpose  
Provides a high-level structure for determining tank level changes based on valve comparisons, encapsulating the shared logic across all lower-level skills.  

## When to Use  
When a valve is opened and its associated tank pair comparison (LOW, EQUAL, HIGH) needs to be evaluated to determine the resulting tank levels.  

## Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Active valve (V1: A-B, V2: B-C, V3: C-D)  
- Comparison case (LOW, EQUAL, HIGH) between the valve's assigned tanks  

## Workflow  
1. **Determine Comparison Case**: Compare the left and right tanks of the valve's assigned pair (e.g., A-B for V1).  
2. **Select Delta Vector**: Apply the valve's predefined delta vector based on the comparison case (LOW, EQUAL, HIGH), using the relevant lower-level skill (e.g., state-prediction-tk03-h01 for V1, state-prediction-tk03-h02 for V2, etc.).  
3. **Apply Delta**: Update all four tanks simultaneously using the delta vector, clamping any negative values to zero.  
4. **Output Result**: Return the new tank levels after applying the delta.  

## Verification  
- Confirm consistency across all tested comparison cases for each valve.  
- Validate that delta vectors are applied to all tanks simultaneously, even if only two are directly involved.  
- Ensure negative tank levels are clamped to zero as specified.  

## Constraints / Guardrails  
- Delta vectors are determined by the specific valve and comparison case, not by tank pair interactions beyond the valve's assignment.  
- The process assumes consistent rules for all tested cases, with untested scenarios requiring further validation.  
- No conflicting delta vectors should be applied across different valves in the same step.  

## Output  
Updated tank levels [A, B, C, D] after applying the valve's delta vector based on the comparison case.
