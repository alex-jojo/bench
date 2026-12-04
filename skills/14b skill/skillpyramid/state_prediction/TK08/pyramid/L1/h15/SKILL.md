---
name: state-prediction-tk08-h15
description: |
  Predict tank level changes after valve action using comparison-based rules
---

# Valve Effects Based on Comparison

## Purpose
Predict water level changes in tanks A-D after opening a specific valve, based on comparison states (HIGH/LOW/EQUAL) between connected tanks

## When to Use
When simulating the effect of opening V1, V2, or V3 on tank levels [A, B, C, D]

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Target valve (V1, V2, or V3) to be opened

## Workflow
1. Identify the valve to be opened (V1, V2, or V3)
2. [reuse skill: valve-comparison-logic | when: determining comparison state | provides: HIGH/LOW/EQUAL for connected tanks]
3. Apply valve-specific rules based on comparison state:
   - **V1 (A-B):**
     - HIGH: B increases by 1 (A > B)
     - LOW: B decreases by 1 (A < B)
     - EQUAL: A increases by 1, B decreases by 1 (A = B)
   - **V2 (B-C):**
     - HIGH: B increases by 1, C decreases by 1 (B > C)
     - LOW: Untested in this trajectory
     - EQUAL: Untested in this trajectory
   - **V3 (C-D):**
     - LOW: C decreases by 1, D increases by 1 (C < D)
     - HIGH: Untested in this trajectory
     - EQUAL: Untested in this trajectory

## Verification
Confirm that:
- V1's HIGH case matches observed example [7,4,4,12] → [7,5,4,12]
- V1's LOW case matches observed example [5,6,2,13] → [5,5,2,14]
- V1's EQUAL case matches observed example [5,5,2,14] → [6,4,1,14]
- Comparison state is determined using valve-comparison-logic

## Constraints / Guardrails
- Only applies to the specific valve being opened
- Untested scenarios may have undefined behavior
- Resulting levels cannot be negative (set to 0 if needed)

## Output
Predicted water levels [A, B, C, D] after valve action
