# Predict Queue After K1 Press (BOTH_LEFT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 when both red cards are in positions 1-3 (BOTH_LEFT case) for instance Q01.

## Possible Strategies
1. Identify the target color (R) based on K1 inspection
2. Locate both R cards in the current queue (positions 1 and 3)
3. Apply the deterministic rule: swap the two R cards within the left half
4. Update the queue with the new positions of R cards

## Retrieved Lessons
- From state-prediction-q01-h02: When both R cards are in the left half (BOTH_LEFT), pressing K1 swaps their positions (e.g., [R44, G72, R61, ...] → [R61, G72, R44, ...])
- From state-prediction-q01-h06: Confirmed that K1 with BOTH_LEFT case swaps the two R cards in positions 1-3

## Execution Checklist
1. Verify current queue: [R78, B27, R5, G83, B43, G55]
2. Confirm R cards are in positions 1 and 3 (BOTH_LEFT case)
3. Apply rule: Swap positions 1 and 3
4. Resulting queue: [R5, B27, R78, G83, B43, G55]

## Cautions
- This rule applies only to the BOTH_LEFT case for K1/R
- No evidence exists for K1 behavior when R cards are in other configurations (SPLIT or BOTH_RIGHT)
- Always verify position boundaries (1-3 for left half)

Current observations and environment feedback always override this skill.