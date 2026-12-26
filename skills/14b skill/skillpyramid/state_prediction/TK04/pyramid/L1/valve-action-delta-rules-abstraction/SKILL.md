---
name: valve-action-delta-rules-abstraction
description: |
  Abstract skill for predicting tank level changes based on valve actions and tank comparisons
---

# Valve Action Delta Rules Abstraction  

## Purpose  
Define a generalized process for determining tank level changes when a valve is opened, based on pairwise tank comparisons (HIGH, EQUAL, LOW) and predefined delta vectors.  

## When to Use  
When simulating the effect of opening a single valve (V1, V2, or V3) in a system with four tanks (A, B, C, D), where the valve's action depends on the relative levels of its assigned tanks.  

## Inputs / Expected Context  
- Current tank levels `[A, B, C, D]`  
- Specified valve to open (V1, V2, or V3)  
- Predefined delta rules for the valve's comparison cases (HIGH, EQUAL, LOW)  

## Workflow  
1. **Identify the specified valve** (V1, V2, or V3).  
2. **Determine the comparison case** for the valve’s assigned tanks:  
   - V1 (A-B): Compare A and B → HIGH (A > B), EQUAL (A = B), LOW (A < B)  
   - V2 (B-C): Compare B and C → HIGH (B > C), EQUAL (B = C), LOW (B < C)  
   - V3 (C-D): Compare C and D → HIGH (C > D), EQUAL (C = D), LOW (C < D)  
3. **Retrieve the delta vector** for the valve and comparison case from a predefined rule table.  
4. **Apply the delta** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`  
5. **Output the updated tank levels** after clamping negative values to zero.  

## Verification  
- Confirm that the delta vector matches the valve’s assigned comparison case.  
- Ensure all tank levels are nonnegative after applying the delta.  

## Constraints / Guardrails  
- Only one valve can be opened per action.  
- Delta vectors must be applied to all four tanks simultaneously.  
- Negative tank levels are clamped to zero.  

## Output  
- Updated tank levels `[A', B', C', D']` after applying the valve action and clamping.
