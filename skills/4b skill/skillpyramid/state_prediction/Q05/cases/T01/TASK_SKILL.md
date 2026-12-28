# Key Press Rearrangement Rules Based on Color and Position

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color R and case SPLIT, based on color-swapping rules and position-based rearrangement.

## Possible Strategies
1. Identify the two Red cards in the current queue
2. Determine their positions (BOTH_LEFT, BOTH_RIGHT, or SPLIT)
3. Swap their order in the queue regardless of initial positions

## Retrieved Lessons
- Pressing K2 reverses the order of the two Red cards (state-prediction-q05-h14)
- SPLIT case requires swapping cards from different halves (state-prediction-q05-h12)
- Color-swapping applies to all cases, not just specific positions (state-prediction-q05-h14)

## Execution Checklist
1. Identify Red cards in current queue: R47 (pos 1), R62 (pos 4)
2. Confirm case: SPLIT (one in first half, one in second)
3. Swap Red cards' positions: R62 → pos 1, R47 → pos 4
4. Preserve other cards in their original order

## Cautions
- Case determination must match observed card positions
- Swapping occurs regardless of initial arrangement
- Unobserved edge cases (e.g., K2 in BOTH_LEFT) remain undefined
- Current observations and environment feedback always override this skill

Current observations and environment feedback always override this skill.