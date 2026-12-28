# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Define a unified framework for predicting queue states after pressing K2 with R inspection and BOTH_LEFT case.

## Possible Strategies
1. Identify R cards in the queue
2. Confirm they are in positions 1-3 (BOTH_LEFT case)
3. Apply K2 rearrangement rule (swap first card with sixth card)

## Retrieved Lessons
- color-based-queue-manipulation-pattern (color inspection logic)
- key-press-rearrangement-color-queue-pattern (case-based rearrangement rules)
- state-prediction-q03-h09 (specific rule for K2 in BOTH_LEFT: swap first with sixth)

## Execution Checklist
1. **Inspect Color**: Confirm inspected color is R (K2)
2. **Determine Branch**: Verify both R cards are in positions 1-3
3. **Apply Rearrangement Rule**: Swap first card (R5) with sixth card (G33)
4. **Update Queue**: Rearrange queue according to the rule

## Cautions
- Assumes color inspection matches K2's assigned color (R)
- Case classification must be accurate
- Rule application may vary in edge cases not explicitly defined

Current observations and environment feedback always override this skill.