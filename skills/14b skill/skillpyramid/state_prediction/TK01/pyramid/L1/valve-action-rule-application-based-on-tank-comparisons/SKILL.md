---
name: valve-action-rule-application-based-on-tank-comparisons
description: |
  Abstract procedural schema for determining valve action effects through tank comparison states and delta vector application
---

# Valve Action Rule Application Based on Tank Comparisons

## Purpose
Define a generalized framework for predicting water level changes after a valve action by evaluating tank comparison states (HIGH, LOW, EQUAL) and applying valve-specific delta vectors.

## When to Use
When a single valve is opened and the system needs to compute new water levels based on the current state of assigned tanks and predefined valve rules.

## Inputs / Expected Context
- Current water levels in tanks A, B, C, D
- Specific valve being opened (V1, V2, or V3)
- Predefined rule table mapping valve-comparison-case pairs to delta vectors

## Workflow
1. **Identify the valve** being opened (V1, V2, or V3)
2. **Compare assigned tanks** for the valve:
   - V1: A vs. B
   - V2: B vs. C
   - V3: C vs. D
   - Classify as HIGH (left > right), LOW (left < right), or EQUAL
3. **Retrieve delta vector** from valve-specific rule table using comparison case
4. **Apply delta vector** to all four tanks simultaneously:
   - Update each tank: `new_level = max(0, current_level + delta[i])`
5. **Clamp negative values** to zero

## Verification
- Confirm delta vector matches valve's rule for the observed comparison case
- Validate all tank levels are non-negative after application
- Ensure consistency with trajectory-based skills for tested cases

## Constraints / Guardrails
- Delta vectors are defined in lower-level skills and vary by valve/comparison case
- This pattern assumes existence of a rule table (not implemented here)
- Unobserved comparison cases may require fallback rules or additional testing

## Output
A new state of water levels in tanks A, B, C, D after applying the valve's delta vector, with all values ≥ 0
