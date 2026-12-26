# Queue Rearrangement for K2 (R) in BOTH_RIGHT Configuration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when the inspected color R cards are in BOTH_RIGHT positions (positions 4-6), using instance-specific rearrangement rules.

## Possible Strategies
Apply the key-specific permutation rule for K2 (R) in the BOTH_RIGHT branch, which involves swapping positions 2 and 4 of the queue based on observed patterns from Q05 instance trajectories.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides general framework for key-specific color branch operations
- **state-prediction-q05-h03**: Demonstrates application for K2/R/BOTH_RIGHT in Q05 instance
- **state-prediction-q05-h17**: Shows K2/R/BOTH_RIGHT rule as swapping positions 2 ↔ 4

## Execution Checklist
1. Identify R cards in the current queue (R5 at position 4, R94 at position 5)
2. Confirm both R cards are in positions 4-6 (BOTH_RIGHT case)
3. Apply the K2-specific rearrangement rule for R/BOTH_RIGHT: swap positions 2 and 4
4. Generate the next_state queue with the new order

## Cautions
- Assumes consistent rule application across states for K2/R/BOTH_RIGHT
- Relies on instance-specific rules from Q05 trajectories
- Does not handle unobserved branch types or keys

Current observations and environment feedback always override this skill.