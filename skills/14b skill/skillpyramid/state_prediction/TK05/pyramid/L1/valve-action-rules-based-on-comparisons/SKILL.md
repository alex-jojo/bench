---
name: valve-action-rules-based-on-comparisons
description: |
  Abstract schema for predicting tank level changes via conditional delta vectors based on pairwise comparisons between assigned tanks.
---

# Valve Action Rules Based on Pairwise Comparisons

## Purpose  
Define a generalized framework for predicting tank level changes when a valve is opened, using predefined delta vectors that depend on the relative levels of the valve's assigned tanks (HIGH, EQUAL, LOW).

## When to Use  
When a single valve (V1, V2, or V3) is opened, and the system must update all four tank levels based on the comparison between the valve’s assigned tank pair and a predefined rule table mapping comparison cases to delta vectors.

## Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Predefined rule table mapping valve-comparison-case pairs to delta vectors  

## Workflow  
1. **Identify the specified valve** (V1: A-B, V2: B-C, V3: C-D) and its assigned tank pair.  
2. **Compare the assigned tanks** to determine the relationship:  
   - HIGH (left > right)  
   - EQUAL (left = right)  
   - LOW (left < right)  
3. **Retrieve the delta vector** for the valve and comparison case from the rule table.  
4. **Apply the delta vector** to all four tanks simultaneously:  
   - Update each tank level as `max(0, current_level + delta[i])`.  
5. **Output the new tank levels** after clamping negative values to zero.  

## Verification  
- Confirm the rule table matches observed rules for the valve-comparison-case pair.  
- Ensure all tank levels are nonnegative after applying the delta.  

## Constraints / Guardrails  
- Only one valve is opened at a time.  
- Delta vectors are specific to the valve and comparison case; they may vary across trajectories.  
- Unobserved comparison cases (e.g., EQUAL for a valve with no evidence) remain unresolved and should not be assumed.  

## Output  
A predicted state of all four tanks [A, B, C, D] after applying the valve’s action based on the comparison case and delta vector.
