---
name: valve-action-rules-based-on-tank-comparisons
description: |
  Abstract schema for predicting tank level changes based on valve-comparison states (HIGH/EQUAL/LOW) for V1 (A-B), V2 (B-C), V3 (C-D), with constrained simultaneous adjustments.
---

# Valve Action Rules Based on Tank Comparisons

## Purpose
Define a generalized schema for how valve actions (V1, V2, V3) modify tank levels based on pairwise comparisons (HIGH, EQUAL, LOW) between assigned tanks, with simultaneous -1, 0, or +1 adjustments per tank and non-negative clamping.

## When to Use
Apply when predicting water level changes after opening a valve, given the current tank levels [A, B, C, D] and the valve’s assigned tank pair (V1: A-B, V2: B-C, V3: C-D).

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison state between the valve’s assigned tanks (HIGH, EQUAL, LOW)

## Workflow
1. **Identify Valve Pair**:  
   - V1: A vs. B  
   - V2: B vs. C  
   - V3: C vs. D  
2. **Determine Comparison State**:  
   - HIGH: Left tank > Right tank  
   - EQUAL: Left tank = Right tank  
   - LOW: Left tank < Right tank  
3. **Apply Rule-Based Changes**:  
   - For each valve, apply predefined level changes based on the comparison state (see "Verification" for examples).  
   - All changes occur simultaneously.  
   - Clamp levels to 0 if negative.  

## Verification
- Confirm changes align with the valve’s comparison state and assigned tank pair.  
- Example: If V1 is opened and A < B (LOW), A increases by 1, B decreases by 1, and D increases by 1.  
- Example: If V2 is opened and B > C (HIGH), D decreases by 1.  
- Example: If V3 is opened and C < D (LOW), B increases by 1.  

## Constraints / Guardrails
- Changes must be -1, 0, or +1 for all tanks.  
- Levels cannot drop below 0.  
- Unresolved cases (e.g., V1 HIGH, V3 EQUAL) must be explicitly noted as untested.  

## Output
- Predicted water levels [A', B', C', D'] after applying the valve’s action.
