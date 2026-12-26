# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 when both R cards are in the left half (positions 1–3), applying color-specific positional rules.

## Possible Strategies
1. Confirm R card positions match BOTH_LEFT case (positions 1–3).
2. Execute K2 press transformation based on color position case (swap first and third positions).
3. Predict resulting queue state while accounting for action cost.

## Retrieved Lessons
- **K2 (R) - BOTH_LEFT**: Swap first and third positions of the left half (positions 1–3) as observed in state-prediction-q03-h11.
- **Action Cost**: Each press costs one action, even if the queue appears unchanged (color-driven-positional-rearrangement).

## Execution Checklist
- **State Check**: Verify R cards are in positions 1–3 (current queue: R5, R56, B41, B86, G73, G33).
- **Action**: Press K2 to trigger swap of positions 1 and 3.
- **Result**: New queue becomes [B41, R56, R5, B86, G73, G33].

## Cautions
- Ensure action cost is accounted for even if queue appears unchanged.
- Verify position case matches before applying transformation rules.
- Account for potential color distribution changes from previous actions.

Current observations and environment feedback always override this skill.