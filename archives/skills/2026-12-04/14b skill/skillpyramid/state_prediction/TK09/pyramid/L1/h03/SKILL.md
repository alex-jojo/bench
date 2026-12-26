---
name: state-prediction-tk09-h03
description: |
  Skill: Valve Behavior from Trajectory H03 with Reused Comparison Logic
---

# Valve Behavior from Trajectory H03

## Purpose
Predict water level changes after opening V2 or V3 based on observed rules from trajectory H03, using a reusable comparison mechanism.

## When to Use
When simulating valve operations (V2 or V3) in trajectory H03 with known effect rules for specific comparison states.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V2 or V3)
- Predefined effect rules for the valve:
  - **V2 (B-C):** 
    - HIGH (B > C): B +1, C -1
    - EQUAL (B = C): No observed data
    - LOW (B < C): Untested
  - **V3 (C-D):** 
    - LOW (C < D): A -1, D +1
    - EQUAL (C = D): No observed data
    - HIGH (C > D): Untested
- Note: V3's effect on A and D may contradict its assigned tanks (C-D only)

## Workflow
1. Identify the valve to open (V2 or V3).
2. Define the valve-specific effect rules from trajectory H03.
3. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: updated water levels]
   - Pass current levels, valve, and predefined effect rules as inputs
4. Return the updated water levels [A, B, C, D] after applying the valve's effect.

## Verification
- Confirm the correct valve-specific effect rules were used
- Validate the comparison state (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes
- Verify no tank level is negative after clamping
- Note: V3's A/D changes may indicate a data inconsistency

## Constraints / Guardrails
- Only V2 and V3 are used in this trajectory
- Effect rules for V2 and V3 are limited to observed cases
- Untested scenarios (EQUAL/HIGH for V2/V3) may produce unexpected results
- V3's effect on A and D may reflect a data inconsistency

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on trajectory H03 rules
