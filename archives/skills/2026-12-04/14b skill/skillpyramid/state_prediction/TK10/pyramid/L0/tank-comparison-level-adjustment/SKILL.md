---
name: tank-comparison-level-adjustment
description: |
  Skill: Evaluate tank comparison (HIGH/EQUAL/LOW) and apply base level changes based on valve assignment
---

# Tank Comparison Level Adjustment

## Purpose
Determine the relative levels of two tanks connected by an open valve (HIGH, EQUAL, or LOW) and apply predefined base adjustments to the tanks based on the comparison result.

## When to Use
When a valve is opened and its assigned tank pair (V1: A/B, V2: B/C, V3: C/D) needs to be evaluated for level changes based on their comparison state.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. Identify the two tanks connected by the opened valve:
   - V1: Compare A and B
   - V2: Compare B and C
   - V3: Compare C and D
2. Determine the comparison result:
   - HIGH: Left tank level > Right tank level
   - EQUAL: Left tank level == Right tank level
   - LOW: Left tank level < Right tank level
3. [reuse skill: tank-comparison-level-adjustment | when: valve-specific rules applied | provides: level adjustment logic]
4. Apply the base level changes for the valve and comparison state:
   - Adjust tank levels according to the valve-specific rules (defined in trajectory skills)
   - Clamp any negative tank levels to 0
5. Return the updated tank levels

## Verification
- Confirm that the comparison state (HIGH/EQUAL/LOW) matches the actual tank levels
- Ensure that the base level changes are applied exactly as defined for the valve and comparison state
- Verify that no tank level falls below 0 after adjustments

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Changes are applied to all tanks simultaneously
- Negative tank levels are clamped to 0

## Output
The updated water levels of all four tanks [A, B, C, D] after applying the base valve-specific adjustments based on the comparison state
