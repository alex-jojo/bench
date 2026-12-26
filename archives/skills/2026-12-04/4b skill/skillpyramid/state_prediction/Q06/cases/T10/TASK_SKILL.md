# Key-Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing a key with color inspection and positional case constraints.

## Possible Strategies
1. Identify the color assigned to the pressed key (K1: G, K2: B, K3: R).
2. Locate both instances of the color in the current queue.
3. Determine the positional case (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
4. Apply the rearrangement rule based on the case:
   - BOTH_LEFT: Move both cards to the right half.
   - BOTH_RIGHT: Move both cards to the left half.
   - SPLIT: Swap the cards to each other's halves.
5. Generate the new queue after rearrangement.

## Retrieved Lessons
- **key-color-position-rearrangement**: General rule for rearranging cards based on color and position.
- **state-prediction-q06-h08**: Specific rule for K3 (R) in SPLIT case: swap cards to each other's halves.
- **state-prediction-q06-h07**: K3 (R) in SPLIT case moves the second half card to the end, but this conflicts with the general rule of swapping.

## Execution Checklist
1. **Identify color**: K3 is assigned to R.
2. **Locate R cards**: Current queue has R33 (position 1) and R55 (position 6).
3. **Determine positional case**: One R card in left half (1-3), one in right half (4-6) → SPLIT.
4. **Apply SPLIT rule**: Swap the two R cards to each other's positions.
5. **Generate new queue**: R55 (position 1), B13, B67, G66, G91, R33 (position 6).

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- May fail if queue state changes unexpectedly.
- SPLIT case for K3 (R) requires swapping cards, not moving one to the end as per some conflicting rules.
- The same key and case always use the same rearrangement rule.