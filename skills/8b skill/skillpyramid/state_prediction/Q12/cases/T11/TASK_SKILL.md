# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 with color G in BOTH_RIGHT position case using defined rearrangement rules.

## Possible Strategies
1. Confirm K2's color (G) from inspection_colors
2. Verify position case (BOTH_RIGHT) by checking G card positions
3. Apply K2's rearrangement rule for BOTH_RIGHT case
4. Generate next_state queue based on the rule

## Retrieved Lessons
- For K2 (Green) in BOTH_RIGHT case: "No change" per rearrangement-rules-keys-k1-k2-k3
- The same key and case always use the same rearrangement rule
- Actions that leave the queue unchanged still cost one action

## Execution Checklist
- Verify G cards are in positions 4-6 (current queue: G27 at 4, G99 at 6)
- Apply K2's BOTH_RIGHT rule: No change to queue
- Output the original queue as next_state

## Cautions
- Assumes rule consistency for same key/case
- No action_space available for execution
- Verify position case matches before applying rules

Current observations and environment feedback always override this skill.