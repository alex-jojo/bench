# Queue Rearrangement Prediction for K2

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (which inspects color R) when both red cards are in the right half (positions 4-6) of the queue.

## Possible Strategies
1. Identify the positions of both red cards in the current queue
2. Confirm the branch type is BOTH_RIGHT (both red cards in positions 4-6)
3. Apply the key-specific permutation rule for K2 with BOTH_RIGHT branch

## Retrieved Lessons
- From "color-branch-rearrangement" base skill: Branch-specific rules are defined per key and branch type
- From "state-prediction-q05-h14": K2 with SPLIT branch swaps positions 2 and 5
- From "state-prediction-q05-h17": K2 with BOTH_RIGHT branch swaps positions 2 and 4

## Execution Checklist
1. **Identify red cards**: In current queue [G9, B76, B12, R19, G87, R38], red cards are R19 (position 4) and R38 (position 6)
2. **Confirm branch type**: Both red cards are in positions 4-6 → BOTH_RIGHT
3. **Apply K2-BOTH_RIGHT rule**: Swap positions 2 (B76) and 4 (R19)
4. **Construct new queue**: [G9, R19, B12, B76, G87, R38]

## Cautions
- Rule application assumes the same key-branch combination always uses the same permutation
- If no rule is defined for a key-branch pair, the action may have undefined behavior
- Branch type determination must be accurate before applying rules

Current observations and environment feedback always override this skill.