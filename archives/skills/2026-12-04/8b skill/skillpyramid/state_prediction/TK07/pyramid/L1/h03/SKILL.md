---
name: state-prediction-tk07-h03
description: |
  Applies concrete valve adjustment rules for specific comparison scenarios, delegating to shared comparison-based logic for known cases while retaining unresolved logic.
---

# Valve Adjustment for Observed Comparisons

## Purpose
Applies concrete valve adjustment rules for specific comparison scenarios (LOW, HIGH, EQUAL) observed in the trajectory, delegating to shared comparison-based logic for known cases while retaining unresolved logic.

## When to Use
- When a valve (V1, V2, or V3) is opened and its connected tanks' comparison state is known from observed examples.
- For comparison types with defined rules (LOW for V1, HIGH for V2, EQUAL for V3).

## Inputs / Expected Context
- Current tank levels [A, B, C, D]
- Valve to open (V1, V2, or V3)
- Comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks

## Workflow
1. **Determine comparison**: Evaluate the comparison (HIGH, EQUAL, LOW) between the two tanks connected to the opened valve.
2. **Apply shared logic**: [reuse skill: valve-adjustment-based-on-comparison | when: known comparison | provides: standardized level changes]
3. **Handle unresolved cases**: For untested scenarios (e.g., V3 HIGH), retain original notes about lack of evidence.
4. **Clamp levels**: Set any negative tank level to zero.
5. **Return new levels**: Output the adjusted [A, B, C, D] after all changes.

## Verification
- Confirm the comparison result matches the valve's connected tanks.
- Validate that known cases use the shared skill's rules.
- Ensure unresolved cases are explicitly noted with their original constraints.

## Constraints / Guardrails
- Only the specified valve is active; others remain unchanged.
- Reuse the shared skill for known comparison types only.
- Zero-clamping is mandatory for all tanks.
- Unresolved cases must retain original uncertainty notes.

## Output
Adjusted tank levels [A, B, C, D] after applying the valve's comparison-based changes, with unresolved cases documented.
