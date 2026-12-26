# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (B inspection) when both B cards are in the right half (positions 4-6) of the queue.

## Possible Strategies
Apply the key-specific rearrangement rule for K1/BOTH_RIGHT: Move the first card in the right half (positions 4-6) to the front, then append the left half (positions 1-3), then the remaining right half cards.

## Retrieved Lessons
- **color-branch-rearrangement**: Provides the general framework for key-specific color branch rules
- **state-prediction-q05-h15**: Confirms the rule for K1/BOTH_RIGHT: Move right-half first card to front, then left half, then remaining right half
- **state-prediction-q05-h18**: Validates that K1's BOTH_RIGHT branch moves the leftmost B card (in right half) to position 1

## Execution Checklist
1. Identify B cards in current queue: B38 (position 4) and B66 (position 5)
2. Confirm branch type: BOTH_RIGHT (both B cards in positions 4-6)
3. Apply K1/BOTH_RIGHT rearrangement:
   - Move first right-half card (B38 from position 4) to front
   - Append left half (positions 1-3: R83, G24, G38)
   - Append remaining right half (positions 5-6: B66, R35)
4. Construct new queue: [B38, R83, G24, G38, B66, R35]

## Cautions
- This rule applies only to K1 with BOTH_RIGHT branch configuration
- Assumes consistent rearrangement patterns across states
- Does not handle untested branch types for K1 (BOTH_LEFT, SPLIT)
- Requires explicit rule table for precise execution

Current observations and environment feedback always override this skill.