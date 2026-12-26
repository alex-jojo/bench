# Predict Queue After K3 Press (R in BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Queue rearrangement prediction for instance Q06 when pressing K3 (R color) with both R cards in positions 4-6 (BOTH_RIGHT).

## Possible Strategies
Apply the key-specific rearrangement rule for K3 when R cards are in the right half of the queue. The rule is to swap positions 5 and 6 (as per state-prediction-q06-h13).

## Retrieved Lessons
- **key-color-branch-rearrangement-rules**: Provides schema for conditional permutations based on key/branch.
- **state-prediction-q06-h13**: Confirms that K3 (R) in BOTH_RIGHT swaps positions 5 and 6.
- **state-prediction-q06-h10**: References position case handling for K3 presses, though with conflicting rules (see cautions).

## Execution Checklist
1. Confirm both R cards are in positions 4-6 (BOTH_RIGHT case).
2. Swap positions 5 and 6 in the queue.
3. Verify the new queue matches the rule table entry for [K3][BOTH_RIGHT].

## Cautions
- Conflicting rules exist between state-prediction-q06-h13 (swap 5-6) and state-prediction-q06-h10 (rearrange to [1,2,3,5,6,4]).
- Prioritize h13's rule (swap 5-6) as it is explicitly mentioned in the framework.
- Position indices are 1-based from front to back.

Current observations and environment feedback always override this skill.