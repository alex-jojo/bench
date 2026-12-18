# Predict Queue After K2 Press in Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color G) with a split position case, applying consistent rearrangement rules for the color-key association.

## Possible Strategies
1. Identify both G cards in the current queue.
2. Confirm the split case (one G in positions 1-3, one in 4-6).
3. Apply K2's split case rule: move the rightmost G card to position 4.
4. Generate the next_state by reordering the queue.

## Retrieved Lessons
- **K2 (G) in SPLIT case**: Move the rightmost G card to position 4 (as observed in state-prediction-q11-h03 and h05).
- **Consistent rule application**: Ensure the same key/case pair uses the same transformation across steps.
- **Position tracking**: Verify the split case positioning before rearrangement.

## Execution Checklist
- **Step 1**: Locate G cards in the current queue.
  - Current queue: G11 (position 1), G31 (position 5) → confirmed split case.
- **Step 2**: Apply K2's split case rule.
  - Move G31 (position 5) to position 4.
  - Shift the card at position 4 (B56) to position 5.
- **Step 3**: Generate next_state.
  - New queue: [G11, R53, B53, G31, B56, R70].

## Cautions
- Ensure no other rules (e.g., BOTH_LEFT/BOTH_RIGHT) are mistakenly applied for K2.
- Verify the split case positioning before rearrangement.
- The rule for K2's split case is derived from observed examples and may require validation in other contexts.

Current observations and environment feedback always override this skill.