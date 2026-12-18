# Predict Queue After K2 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Blue) with a split case configuration using position-based rearrangement rules.

## Possible Strategies
1. Confirm the split case for color B in the current queue.
2. Apply the known rule for K2 (Blue) in split cases: pressing K2 has no effect on the queue.
3. Return the original queue as the result.

## Retrieved Lessons
- **state-prediction-q09-h20**: Confirms that pressing K2 in a split case has no effect on the queue.
- **state-prediction-q09-h16**: States that for K2 (Blue) in split cases, the queue remains unchanged.

## Execution Checklist
- **Confirm Split Case**: Verify that one Blue card is in positions 1–3 and the other in positions 4–6.
- **Apply Rule**: Since the split case is confirmed, apply the rule that pressing K2 has no effect.
- **Return Result**: The queue remains unchanged after pressing K2.

## Cautions
- Ensure the split case is correctly identified before applying the rule.
- Actions that leave the queue unchanged still cost an action, so this must be accounted for in the budget.
- This rule is specific to K2 (Blue) in split cases and does not apply to other keys or cases.

Current observations and environment feedback always override this skill.