# Card Queue Rearrangement for K1 (R) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both R cards are in positions 4-6 (BOTH_RIGHT branch), based on observed patterns from instance Q04.

## Possible Strategies
1. Identify R cards in positions 4-6 (BOTH_RIGHT)
2. Apply the K1-BOTH_RIGHT rule: swap first and last positions of the queue (as observed in trajectory H12)
3. Verify against other potential rules from instance-specific observations

## Retrieved Lessons
- From **state-prediction-q04-h12**: K1 (R) - BOTH_RIGHT swaps first and last positions of the queue. Evidence: `[G24, B10, B97, ...]` → `[B97, G24, B10, ...]` (first and last swapped)
- From **state-prediction-q04-h14**: K1 (R) - BOTH_LEFT moves first element of right half to end, but this case requires different handling
- From **state-prediction-q04-h08**: K1 (R) - SPLIT moves right R card to position 4 and swaps left green card to position 6, but this case is BOTH_RIGHT

## Execution Checklist
1. Confirm R cards are in positions 4-6 (BOTH_RIGHT)
2. Swap first (position 1) and last (position 6) cards in the queue
3. Validate the new queue matches the expected pattern from H12

## Cautions
- This rule applies only when R cards are in BOTH_RIGHT positions (4-6)
- No direct evidence for K1-BOTH_RIGHT in other instance trajectories
- Avoid assuming this rule applies to different keys or branches without verification

Current observations and environment feedback always override this skill.