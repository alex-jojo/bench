# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color R) with SPLIT case, applying the rearrangement rules for the key's color and positional grouping.

## Possible Strategies
1. Identify the positions of the two R cards in the current queue.
2. Confirm they are in SPLIT positions (one in left half, one in right half).
3. Apply the rearrangement rule for K3 (R) in SPLIT case: swap the right R card with the left R card, moving the right card to the left half.

## Retrieved Lessons
- **Key Press Rearrangement Rules**: For K3 (R) in SPLIT case, swap the right R card with the left R card (move right card to left half).
- **Color-Based Swapping**: When the SPLIT case is active, the two cards of the key's color are swapped to align with the rule.

## Execution Checklist
1. **Locate R Cards**: Check the current queue for the two R cards.
   - Current queue: G32 (1), R34 (2), G16 (3), B69 (4), B46 (5), R23 (6).
   - R cards are at positions 2 (left half) and 6 (right half) → SPLIT case.

2. **Apply K3 (R) SPLIT Rule**: Swap the right R card (position 6) with the left R card (position 2).
   - Move R23 (position 6) to the left half (position 3).
   - Move R34 (position 2) to the right half (position 6).

3. **Verify Outcome**: Confirm the R cards are now in positions 3 and 6, satisfying the SPLIT case rule.

## Cautions
- Assumes the SPLIT case applies to the current queue configuration.
- The rule for K3 (R) in SPLIT case is based on observed patterns, not tested in all scenarios.
- If the queue remains unchanged, the action still costs one budget unit.

Current observations and environment feedback always override this skill.