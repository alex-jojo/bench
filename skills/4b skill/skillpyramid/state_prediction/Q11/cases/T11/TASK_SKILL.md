# Key-Driven Queue Rearrangement for K3 (B) in BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Blue) with case BOTH_LEFT, applying the color-specific rearrangement rule.

## Possible Strategies
1. **Identify the color’s cards**: Locate the two Blue cards in the current queue.
2. **Determine the positional case**: Confirm both Blue cards are in the left half (positions 1–3).
3. **Apply color-specific rules**: Move both Blue cards to the right half (positions 4–6), swapping with right-half cards.
4. **Rearrange the queue**: Execute the rule to modify the queue state.
5. **Check for goal**: Verify if the target state is reached.

## Retrieved Lessons
- **Key-driven-queue-rearrangement-framework**: Case logic for BOTH_LEFT.
- **State-prediction-q11-h06**: K3 (B) in BOTH_LEFT moves cards to the right half.
- **State-prediction-q11-h05**: Consistent swapping of Blue cards regardless of position.

## Execution Checklist
- **Current queue**: [B21, R55, B71, G74, G94, R82]
- **Color**: Blue (B)
- **Case**: BOTH_LEFT (both B cards in positions 1–3)
- **Action**: Press K3
- **Rearrangement**: Swap left Blue card (position 1) with position 4, and right Blue card (position 3) with position 5.

## Cautions
- Assumes the rule table aligns with the retrieved skills; actual effects may vary based on unprovided rules.
- Verify the queue after rearrangement matches the expected pattern.

Current observations and environment feedback always override this skill.