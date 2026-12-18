# Predict K2 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with the BOTH_RIGHT position case, applying consistent rearrangement rules based on color-position mapping.

## Possible Strategies
1. **Identify G Card Positions**: Confirm both G cards are in positions 4-6 (BOTH_RIGHT).
2. **Apply BOTH_RIGHT Rule**: Swap the two G cards with the left half (positions 1-3) based on observed patterns.
3. **Generate Predicted State**: Compute the new queue configuration after applying the rule.

## Retrieved Lessons
- **K2 (Green) in BOTH_RIGHT**: Swap the two G cards (positions 5 and 6) with the left half (positions 1 and 2) based on inferred rules from similar cases.
- **Consistent Behavior**: The same key and case always apply the same transformation rule.

## Execution Checklist
1. **Verify Positioning**: Confirm G cards are in positions 5 and 6 (BOTH_RIGHT).
2. **Apply Rule**: Swap G14 (position 5) with B94 (position 1), and G62 (position 6) with B85 (position 2).
3. **Output Result**: New queue is [G14, G62, R41, R78, B94, B85].

## Cautions
- Assumes rule consistency for color-position cases.
- No explicit rule for K2 BOTH_RIGHT in retrieved skills; inferred from similar cases.
- Action consumes one budget unit regardless of outcome.

Current observations and environment feedback always override this skill.