# Color-Driven Card Rearrangement for K2 (G) in SPLIT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (Green) with SPLIT case, ensuring green cards are rearranged according to the specified rules.

## Possible Strategies
1. Identify the color associated with K2 (Green).
2. Locate the two green cards in the current queue.
3. Determine if they are in SPLIT case (one in left half, one in right half).
4. Apply the SPLIT rule for K2: move the right green card to the front (position 1) and the left green card to the end (position 6).

## Retrieved Lessons
- **K2 (G) - SPLIT**: Move the right green card to the front and the left green card to the end (as observed in trajectory H01).
- **Color-specific rules**: Ensure green cards are rearranged to maintain the SPLIT case after the press.

## Execution Checklist
1. **Identify green cards**: Check positions 3 and 4 in the initial queue.
2. **Confirm SPLIT case**: One green card in left half (position 3), one in right half (position 4).
3. **Apply rule**: Move green card at position 4 (right) to front (position 1), and green card at position 3 (left) to end (position 6).
4. **Generate next_state**: Rearrange the queue accordingly.

## Cautions
- Assumes the rule for K2 in SPLIT is to move the right green to front and left green to end.
- If environment feedback contradicts this, adjust the rule.
- Ensure the queue remains valid after rearrangement.

Current observations and environment feedback always override this skill.