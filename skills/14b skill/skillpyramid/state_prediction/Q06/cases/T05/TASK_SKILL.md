# Queue Rearrangement for K1 (Green) - BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 when both green cards are in the left half (positions 1-3) of the queue.

## Possible Strategies
1. Locate both green cards in the current queue (G33 and G19 in positions 2 and 3)
2. Confirm they are in the left half (positions 1-3) - this is the BOTH_LEFT branch
3. Apply the K1-specific rearrangement rule for this branch: [1, 3, 4, 5, 6, 2]
4. Generate the new queue state by copying cards from the original positions in this order

## Retrieved Lessons
- From state-prediction-q06-h10: When K1 (G) is pressed with both green cards in the left half, the queue rearranges using the pattern [1, 3, 4, 5, 6, 2]. This was confirmed in trajectory H10 with a terminal reward of 1.
- From key-color-branch-rearrangement-rules: The same key and branch always use the same rearrangement rule, ensuring consistency across instances.

## Execution Checklist
1. Verify green cards are in positions 1-3 (BOTH_LEFT case)
2. Apply the [1, 3, 4, 5, 6, 2] rearrangement:
   - Position 1: Original position 1 (B75)
   - Position 2: Original position 3 (G19)
   - Position 3: Original position 4 (R54)
   - Position 4: Original position 5 (B14)
   - Position 5: Original position 6 (R23)
   - Position 6: Original position 2 (G33)
3. Construct new queue: [B75, G19, R54, B14, R23, G33]

## Cautions
- This rule applies only when green cards are in the left half (BOTH_LEFT). If they were in a different branch (SPLIT or BOTH_RIGHT), a different rule would apply.
- The rule is instance-specific to Q06 and may not generalize beyond this context.
- Always verify the branch classification before applying any rearrangement rule.

Current observations and environment feedback always override this skill.