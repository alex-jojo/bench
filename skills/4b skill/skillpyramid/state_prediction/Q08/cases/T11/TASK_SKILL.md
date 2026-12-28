# Predict Queue After K3 Split

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (B color) with SPLIT case, based on the current queue and color-position rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Verify if they are in SPLIT case (one in first half, one in second half).
3. Apply the SPLIT rule for K3 (B): swap B cards to first positions of their respective halves.
4. Generate the next_state with rearranged B cards.

## Retrieved Lessons
- **color-position-queue-rearrangement**: Identifies color-position rules for K3 (B) in SPLIT case.
- **key-press-queue-rearrangement-color-position**: Applies case-specific rearrangement for K3 (B) in SPLIT case.

## Execution Checklist
1. **Locate B cards**: Check current queue for B cards.
   - Current queue: B77 (pos 1), G43 (pos 2), R54 (pos 3), B84 (pos 4), G16 (pos 5), R78 (pos 6).
   - B cards at positions 1 (left half) and 4 (right half) → SPLIT case.

2. **Apply SPLIT rule for K3 (B)**:
   - Move left B (pos 1) to first position of left half (remains pos 1).
   - Move right B (pos 4) to first position of right half (remains pos 4).
   - No change to queue.

3. **Generate next_state**:
   - Queue remains unchanged: [B77, G43, R54, B84, G16, R78].

## Cautions
- Ensure the same key and case always use the same rearrangement rule.
- Verify B card positions before applying swaps.
- If B cards are already in first positions of their halves, pressing K3 leaves the queue unchanged.