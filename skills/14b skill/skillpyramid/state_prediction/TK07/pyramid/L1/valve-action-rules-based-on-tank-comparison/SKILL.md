---
name: valve-action-rules-based-on-tank-comparison
description: |
  Abstract schema for predicting tank level changes based on valve action and tank comparison cases
---

# Valve Action Rules Based on Tank Comparison Cases  

## Purpose  
Define a high-level procedural framework for determining how opening a valve affects tank levels, based on the relative comparison of its connected tanks.  

## When to Use  
When predicting the resulting tank levels after opening a specific valve (V1, V2, or V3), given the initial state of all four tanks.  

## Inputs / Expected Context  
- The current water levels in tanks [A, B, C, D]  
- The valve to open (V1, V2, or V3)  

## Workflow  
1. **Identify the valve** (V1, V2, or V3) to be opened.  
2. **Compare the assigned tanks**:  
   - V1: Compare A and B (A > B = HIGH, A = B = EQUAL, A < B = LOW)  
   - V2: Compare B and C (B > C = HIGH, B = C = EQUAL, B < C = LOW)  
   - V3: Compare C and D (C > D = HIGH, C = D = EQUAL, C < D = LOW)  
3. **Determine the delta vector** for the valve and comparison case from the corresponding lower-level skill.  
4. **Apply the delta vector** to all four tanks simultaneously, clamping any negative values to zero.  

## Verification  
- Confirm that the delta vector matches the rules defined in the specific lower-level skill for the observed comparison case.  
- Ensure all tank levels are clamped to ≥0 after applying the delta.  

## Constraints / Guardrails  
- Only the specified valve is opened; other valves remain inactive.  
- Delta vectors are specific to the valve and comparison case and must be retrieved from the appropriate lower-level skill.  
- Negative tank levels are clamped to zero after applying changes.  

## Output  
A predicted state of all four tanks [A, B, C, D] after the valve is opened, based on the comparison case and delta vector.
