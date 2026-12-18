# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 when the inspected color B is in a split position case.

## Possible Strategies
1. Confirm B card positions in current queue (positions 2 and 5)
2. Verify split case (one B in left half, one in right half)
3. Apply K2's rearrangement rule for split case (swap the two B cards)
4. Calculate new queue state after action

## Retrieved Lessons
- From rearrangement-rules-for-keys-k1-k2-k3: K2 (Blue) in SPLIT case requires swapping the two B cards. This pattern was consistently observed in multiple trajectories.

## Execution Checklist
- Confirm B cards are at positions 2 (B83) and 5 (B5)
- Verify split case: B83 in left half (positions 1-3), B5 in right half (positions 4-6)
- Execute swap action: exchange cards at positions 2 and 5
- Resulting queue: [G91, B5, G77, R73, B83, R58]

## Cautions
- This prediction assumes the rule for K2 in SPLIT case (swap B cards) is valid. No default pattern is provided in context for untested cases.
- The action space is empty, so actual execution would require interface-specific commands not described here.

Current observations and environment feedback always override this skill.