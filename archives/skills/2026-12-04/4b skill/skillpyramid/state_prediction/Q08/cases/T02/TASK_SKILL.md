# Color-Driven Rearrangement Based on Key and Card Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and case BOTH_RIGHT, following the color-position-based rearrangement rules.

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm their positions match the BOTH_RIGHT case (positions 4–6).
3. Apply the K1 (G) rearrangement rule for BOTH_RIGHT: move the left G card to position 1 and the right G card to position 6.
4. Output the resulting queue state.

## Retrieved Lessons
- **K1 (G) - BOTH_RIGHT**: When both G cards are in positions 4–6, the left G card moves to position 1, and the right G card moves to position 6 (as observed in trajectory H17).
- **Queue Positioning**: The same key and case always use the same rearrangement rule.
- **Action Cost**: Each key press costs one action, even if the queue remains unchanged.

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue. In the initial queue, G87 (position 4) and G32 (position 5) are the G cards.
2. **Confirm case**: Verify that both G cards are in positions 4–6 (BOTH_RIGHT case).
3. **Apply rearrangement rule**:
   - Move the left G card (G87 at position 4) to position 1.
   - Move the right G card (G32 at position 5) to position 6.
4. **Output new queue**: The resulting queue after pressing K1 is [G87, B3, R21, B87, R58, G32].

## Cautions
- The case rules must match the current queue positions. If the G cards are not in the correct positions, the rule may not apply.
- Pressing a key with no change to the queue still costs one action. Ensure the rule is applied even if the queue appears unchanged.
- The skill assumes consistent behavior for each key based on observed trajectories. Unresolved cases may require further testing.

Current observations and environment feedback always override this skill.