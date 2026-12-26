# Predict Queue After K2 Press (BOTH_LEFT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (R inspection) when both red cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
Apply the key-specific rearrangement rule for K2 with BOTH_LEFT branch, leveraging the color-branch-rearrangement base skill. This involves:
1. Identifying the positions of both red cards
2. Applying the predefined permutation for K2+BOTH_LEFT
3. Generating the new queue state based on the rule

## Retrieved Lessons
- **color-branch-rearrangement**: Provides general framework for key-specific color branch operations
- **state-prediction-q05-h03**: Contains instance-specific rules for K2 with BOTH_LEFT branch (though not explicitly detailed)
- **state-prediction-q05-h14**: Suggests SPLIT-specific rules may share structural patterns with BOTH_LEFT

## Execution Checklist
1. Confirm current queue state: [R98, R89, B55, G41, B65, G27]
2. Identify red cards: R98 (position 1), R89 (position 2)
3. Determine branch type: BOTH_LEFT (both red cards in positions 1-3)
4. Apply K2-specific rearrangement rule for BOTH_LEFT branch
   - Based on pattern from similar keys (e.g., K1+BOTH_RIGHT moves leftmost card to position 1), likely swaps positions 1 and 2
5. Generate new queue state: [R89, R98, B55, G41, B65, G27]

## Cautions
- Requires accurate identification of branch type
- Assumes consistent rule application for K2/BOTH_LEFT
- Depends on correct interpretation of rule tables
- No explicit rule provided for K2/BOTH_LEFT in retrieved skills; relies on pattern inference

Current observations and environment feedback always override this skill.