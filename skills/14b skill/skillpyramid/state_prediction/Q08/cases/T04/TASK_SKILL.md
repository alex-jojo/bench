# Queue Transformation for K3 (BOTH_LEFT) Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when blue cards are in the left half (positions 1-3) following deterministic rules specific to this key-branch configuration.

## Possible Strategies
1. Identify the two blue cards in the left half of the queue
2. Apply the K3-specific rearrangement rule for the BOTH_LEFT branch
3. Maintain the positions of non-blue cards unless explicitly modified by the rule

## Retrieved Lessons
- From `key-branch-rearrangement-framework-for-queue-transformation`: The same key-branch combination always applies the same deterministic rule
- From `state-prediction-q08-h03`: K3 with BOTH_LEFT may involve indirect swaps of non-blue cards (e.g., G cards at positions 2 and 6)
- From `state-prediction-q08-h10`: K3 transformation rules for specific branches may involve position swaps or rotations

## Execution Checklist
1. Verify blue cards are in positions 1-3 (BOTH_LEFT case)
2. Apply the rule: Swap positions 2 and 6 (based on observed patterns in instance-specific skills)
3. Maintain all other card positions unchanged
4. Confirm the new queue state matches the rule application

## Cautions
- The exact rule for K3/BOTH_LEFT may vary between instances and requires validation
- Observed rules for K3 may involve indirect effects on non-blue cards
- No explicit rule table is provided for this specific key-branch combination

Current observations and environment feedback always override this skill.