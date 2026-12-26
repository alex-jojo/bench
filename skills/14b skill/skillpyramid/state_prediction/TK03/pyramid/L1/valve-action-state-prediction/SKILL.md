---
name: valve-action-state-prediction
description: |
  Abstract skill for predicting tank level changes based on valve actions and pairwise comparisons
---

# Valve Action State Prediction  

## Purpose  
Define a generalized framework for predicting water level changes in tanks A-D when a valve (V1, V2, V3) is opened, based on pairwise comparisons between connected tanks (HIGH, EQUAL, LOW).  

## When to Use  
When a single valve opens and its connected tanks have a known comparison state (HIGH, EQUAL, LOW).  

## Inputs / Expected Context  
- Current water levels [A, B, C, D]  
- Specified valve action (V1, V2, V3)  
- Predefined delta rules for the valve and comparison case  

## Workflow  
1. **Identify the valve** (V1, V2, or V3) and its connected tank pairs:  
   - V1: A-B  
   - V2: B-C  
   - V3: C-D  
2. **Compare the connected tanks** to determine the case:  
   - HIGH: left tank > right tank  
   - EQUAL: left tank == right tank  
   - LOW: left tank < right tank  
3. **Apply the predefined delta vector** for the valve and comparison case.  
4. **Clamp all resulting levels to zero** if negative.  

## Verification  
- Confirm that all tank level updates are applied simultaneously.  
- Ensure no tank level falls below zero.  

## Constraints / Guardrails  
- Only one valve opens at a time.  
- Delta vectors must be predefined for each valve-comparison case.  
- Negative levels are clamped to zero.  

## Output  
A new state [A', B', C', D'] with updated water levels after applying the valve action and delta vector.  

```text  
[reuse skill: state-prediction-tk03-h01 | when: V1 action with A < B | provides: B+1, D-1]  
[reuse skill: state-prediction-tk03-h02 | when: V1 action with A = B | provides: A+1, B-1]  
[reuse skill: state-prediction-tk03-h03 | when: V1 action with A > B | provides: A+1]  
[reuse skill: state-prediction-tk03-h04 | when: V2 action with B > C | provides: D+1]  
[reuse skill: state-prediction-tk03-h05 | when: V2 action with B < C | provides: A-1, B-1, C+1]  
[reuse skill: state-prediction-tk03-h06 | when: V2 action with B = C | provides: A-1, B-1, C-1]  
[reuse skill: state-prediction-tk03-h07 | when: V3 action with C > D | provides: C-1]  
[reuse skill: state-prediction-tk03-h08 | when: V3 action with C < D | provides: A-1, B+1, C+1]  
[reuse skill: state-prediction-tk03-h09 | when: V3 action with C = D | provides: A-1, C-1]  
[reuse skill: state-prediction-tk03-h10 | when: V2 action with B = C | provides: A-1, C-1]  
[reuse skill: state-prediction-tk03-h11 | when: V2 action with B > C | provides: D+1]  
[reuse skill: state-prediction-tk03-h12 | when: V1 action with A = B | provides: A+1, B-1, C-1]  
[reuse skill: state-prediction-tk03-h13 | when: V1 action with A > B | provides: A+1]  
[reuse skill: state-prediction-tk03-h14 | when: V1 action with A < B | provides: B+1, D-1]  
[reuse skill: state-prediction-tk03-h15 | when: V1 action with A > B | provides: A+1]  
[reuse skill: state-prediction-tk03-h16 | when: V2 action with B = C | provides: A-1, C-1]  
[reuse skill: state-prediction-tk03-h17 | when: V1 action with A < B | provides: B+1, D-1]  
[reuse skill: state-prediction-tk03-h18 | when: V1 action with A = B | provides: A+1, B-1]  
[reuse skill: state-prediction-tk03-h19 | when: V2 action with B = C | provides: A-1, C-1]  
[reuse skill: state-prediction-tk03-h20 | when: V3 action with C = D | provides: A-1, C-1]  
```
