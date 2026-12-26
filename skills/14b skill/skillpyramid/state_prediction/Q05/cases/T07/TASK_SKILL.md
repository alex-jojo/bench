# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (B inspection) when the blue cards are in a SPLIT configuration (one in positions 1-3, one in 4-6)

## Possible Strategies
Apply the SPLIT-specific rearrangement rule for K1 (B) via the color-branch-rearrangement base skill. This involves a left rotation by one position as confirmed in trajectory H14.

## Retrieved Lessons
- color-branch-rearrangement: Provides base logic for key-specific permutations based on branch type
- state-prediction-q05-h14: Confirms K1 (B) with SPLIT branch uses left rotation by one
- state-prediction-q05-h03: Validates that K1+SPLIT configuration should trigger specific permutation rules

## Execution Checklist
1. Identify blue cards in current queue: B21 (position 2) and B51 (position 5)
2. Confirm SPLIT configuration (one blue in left half, one in right half)
3. Apply K1-specific SPLIT rule: Left rotation by one position
4. Generate new queue state: [B21, R3, G26, B51, G40, R17]

## Cautions
- Assumes rule consistency across states as defined in trajectory H14
- Does not handle unobserved branch types for K1
- Requires exact knowledge of the left rotation rule for K1+SPLIT

Current observations and environment feedback always override this skill.