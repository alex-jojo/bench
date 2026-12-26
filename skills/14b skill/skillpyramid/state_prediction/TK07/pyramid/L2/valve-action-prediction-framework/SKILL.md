---
name: valve-action-prediction-framework
description: |
  High-level procedural schema for predicting tank level changes via valve actions and tank comparisons
---

# Valve Action Prediction Framework  

## Purpose  
Provide a unified procedural framework for predicting tank level changes after opening a valve, based on tank comparisons and delta vectors defined in lower-level skills.  

## When to Use  
When determining the resulting tank levels after opening a specific valve (V1, V2, or V3), given the initial state of all four tanks. This framework delegates to lower-level skills for specific delta vectors.  

## Inputs / Expected Context  
- Current water levels in tanks [A, B, C, D]  
- Valve to open (V1, V2, or V3)  
- Lower-level skills defining delta vectors for specific valve-comparison cases  

## Workflow  
1. **Identify the valve** (V1, V2, or V3) to be opened.  
2. **Compare the assigned tanks**:  
   - V1: Compare A and B (HIGH, EQUAL, LOW)  
   - V2: Compare B and C (HIGH, EQUAL, LOW)  
   - V3: Compare C and D (HIGH, EQUAL, LOW)  
3. **Retrieve the delta vector** from the appropriate lower-level skill based on the valve and comparison case.  
4. **Apply the delta vector** to all four tanks simultaneously, clamping any negative values to zero.  

## Verification  
- Ensure the delta vector is retrieved from the correct lower-level skill for the observed comparison case.  
- Confirm all tank levels are clamped to ≥0 after applying the delta.  

## Constraints / Guardrails  
- Only the specified valve is opened; other valves remain inactive.  
- Delta vectors are valve-specific and must be retrieved from lower-level skills.  
- Negative tank levels are clamped to zero after applying changes.  

## Output  
A predicted state of all four tanks [A, B, C, D] after the valve is opened, based on the comparison case and delta vector from the corresponding lower-level skill.
