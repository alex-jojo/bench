---
name: valve-comparison-effect-determination
description: |
  Skill to determine tank level changes based on valve comparisons
---

# Valve Comparison and Effect Determination

## Purpose
Provide a reusable mechanism to compare assigned tank levels (LOW, EQUAL, HIGH) and apply predefined changes when a valve is opened.

## When to Use
When a single valve is opened and its assigned tanks need to be compared to determine the appropriate level changes.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules for the valve and comparison state (LOW, EQUAL, HIGH)

## Workflow
1. Identify the tanks assigned to the opened valve:
   - V1: A and B
   - V2: B and C
   - V3: C and D
2. Compare the levels of the assigned tanks:
   - LEFT > RIGHT → HIGH
   - LEFT == RIGHT → EQUAL
   - LEFT < RIGHT → LOW
3. Retrieve the predefined effect rules for the valve and comparison state.
4. [reuse skill: valve-comparison-effect-determination | when: applying delta changes | provides: tank level updates]
   - Adjust each tank's level by the specified delta (-1, 0, +1)
   - Clamp any negative results to 0
5. Return the updated water levels [A, B, C, D]

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0
- Effect rules must be explicitly defined for each valve and comparison state

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons
