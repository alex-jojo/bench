# Valve Comparison Effect Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the water levels in all four tanks after opening a specified valve, based on the comparison between its connected tanks.

## Possible Strategies
1. Confirm the comparison state between the connected tanks of the specified valve.
2. Apply the fixed level changes defined for the valve based on the comparison result.
3. Ensure all tank levels are clamped to zero if negative after adjustments.

## Retrieved Lessons
- Valve V3 (C & D) has no effect when the comparison is EQUAL, as per the observed rules.

## Execution Checklist
- Verify the comparison between C and D is EQUAL (current levels: 1 and 1).
- Apply no changes to any tanks since the EQUAL condition for V3 results in no adjustments.
- Confirm all levels remain non-negative (no clamping needed).

## Cautions
- Assumes the comparison rules are correctly applied; verify tank level boundaries.
- No changes occur for V3 when comparison is EQUAL, even if other tanks might be affected indirectly.

Current observations and environment feedback always override this skill.