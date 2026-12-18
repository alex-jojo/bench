---
name: valve-delta-application
description: |
  Abstract skill for applying fixed delta vectors to all tanks based on valve and comparison case
---

# Valve Delta Application Based on Comparison Cases

## Purpose
Applies deterministic delta vectors to all four tanks (A, B, C, D) when a valve is opened, based on the comparison case of its connected tanks. This pattern is shared across all lower-level skills.

## When to Use
- When predicting water levels after opening a valve (V1, V2, or V3)
- When the comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks is known
- When the delta vector for the valve-comparison pair is defined in a lower-level skill

## Inputs / Expected Context
- Current water levels in [A, B, C, D] order
- Specified valve (V1, V2, or V3)
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks
- Delta vector from a lower-level skill for the given valve-comparison pair

## Workflow
1. **Identify the valve** (V1, V2, or V3) and its connected tanks (A-B for V1, B-C for V2, C-D for V3).
2. **Compare the connected tanks** to determine the case (HIGH, EQUAL, LOW).
3. **Fetch the delta vector** from the corresponding lower-level skill for the valve-comparison pair.
4. **Apply the delta vector** to all four tanks simultaneously:
   - next_state[i] = max(0, before[i] + delta[i])
5. **Return the updated levels** in [A, B, C, D] order.

## Verification
- Confirm the delta vector matches the expected change for the valve-comparison pair.
- Ensure all tank levels are clamped to ≥0 after applying deltas.
- Validate that the same vector is applied to all tanks, even if the valve only connects two.

## Constraints / Guardrails
- **No partial application**: Deltas must be applied to all four tanks simultaneously.
- **Clamping rule**: Negative values are set to 0.
- **Fixed deltas**: The delta vector is fixed per valve-comparison pair and cannot be modified.
- **No extrapolation**: Only use deltas defined in lower-level skills for tested cases.

## Output
Updated water levels in [A, B, C, D] order after applying the valve's delta vector.
