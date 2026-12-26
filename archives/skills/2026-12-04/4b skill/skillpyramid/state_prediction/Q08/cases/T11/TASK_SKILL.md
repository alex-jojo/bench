# Predict Queue After K3 Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 with a SPLIT case, applying color-based rearrangement rules to the current queue.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Confirm their positions (SPLIT case: one in each half).
3. Apply the SPLIT rearrangement rule for K3 (move first B to position 2, second B to position 6).
4. Simulate the key press effect on the queue.

## Retrieved Lessons
- **K3 (B) SPLIT Rule**: Move the first B card to position 2 and the second B card to position 6 (as observed in trajectory H10).
- **Position-Based Swapping**: Cards in the SPLIT case are swapped with specific positions (position 2 and 6) while other cards shift accordingly.

## Execution Checklist
1. **Locate B Cards**: Check the current queue for both B cards.
   - Current queue: B77 (position 1), B84 (position 4) → SPLIT case.
2. **Apply SPLIT Rule**:
   - Move B77 (position 1) to position 2.
   - Move B84 (position 4) to position 6.
3. **Simulate Queue Changes**:
   - Card at position 2 (G43) moves to position 1.
   - Card at position 6 (R78) moves to position 4.
4. **Predict Resulting Queue**:
   - New queue: [G43, B77, R54, R78, G16, B84].

## Cautions
- The exact SPLIT case rearrangement rule is not explicitly defined, so reliance on consistent position-based swapping is assumed.
- Environmental feedback may override predicted outcomes.
- Ensure the queue always contains six distinct cards after rearrangement.