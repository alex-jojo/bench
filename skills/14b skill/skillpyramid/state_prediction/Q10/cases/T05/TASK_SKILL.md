# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Card-rearrangement prediction for key presses based on color inspection and spatial configuration rules.

## Possible Strategies
1. Identify target color cards for pressed key (K2 inspects B)
2. Determine spatial configuration (SPLIT: one blue card in positions 1-3, one in 4-6)
3. Apply key-specific rearrangement rule for configuration (K2 SPLIT: no change)
4. Compute new queue state based on rule

## Retrieved Lessons
- From "state-prediction-q10-h04": K2 (B) - SPLIT configuration results in no change to the queue.
- From "key-driven-color-configuration-rearrangement": Configuration detection must be accurate to ensure correct rule application.

## Execution Checklist
1. Confirm inspection key (K2) and target color (B)
2. Locate both blue cards in current queue: B26 (pos 1) and B62 (pos 6)
3. Determine configuration: SPLIT (one in left half, one in right half)
4. Apply rule: For K2 SPLIT, the queue remains unchanged
5. Verify: Final queue matches initial queue state

## Cautions
- Rule application depends on exact key/configuration pair
- Conflicting rules in different trajectories (e.g., h04 vs h14) require prioritizing Q10-specific rules
- Always validate against provided rule tables for specific instances

Current observations and environment feedback always override this skill.