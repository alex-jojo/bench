# Queue Rearrangement for K3 (Red) - BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both red cards are in positions 4-6 (BOTH_RIGHT configuration).

## Possible Strategies
1. Identify both red cards in the current queue
2. Confirm they are in positions 4-6 (BOTH_RIGHT)
3. Apply the K3-specific rearrangement rule for this configuration
4. Compute the new queue order based on the rule

## Retrieved Lessons
- **key-driven-color-configuration-rearrangement**: Provides the abstract framework for key-based color configuration analysis
- **state-prediction-q10-h04**: Confirms that for K3 (R) - BOTH_RIGHT, the rule involves position swaps between 2 and 6
- **state-prediction-q10-h09**: Demonstrates a concrete example where pressing K3 with BOTH_RIGHT configuration swaps positions 2 and 6

## Execution Checklist
1. **Verify Configuration**: Confirm both red cards are in positions 4-6 (BOTH_RIGHT)
   - Current queue: G73 (1), B20 (2), G10 (3), R56 (4), B91 (5), R26 (6)
   - Red cards at positions 4 and 6 → Valid BOTH_RIGHT case

2. **Apply Rule**: Swap positions 2 and 6 (based on H09 trajectory evidence)
   - Before: [G73, B20, G10, R56, B91, R26]
   - After swap: [G73, R26, G10, R56, B91, B20]

3. **Validate Result**: Ensure the new queue matches the expected pattern
   - Final queue: [G73, R26, G10, R56, B91, B20]

## Cautions
- This rule is specific to K3 and the BOTH_RIGHT configuration
- The rule assumes consistent application across all instances of this configuration
- No evidence exists for K3 with BOTH_LEFT or SPLIT configurations in this skill
- If the rule appears inconsistent with other trajectories, re-evaluate using additional evidence

Current observations and environment feedback always override this skill.