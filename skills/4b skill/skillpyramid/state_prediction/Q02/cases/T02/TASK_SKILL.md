# Predict Queue After Pressing K1 with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (color B) with case SPLIT, applying the color-position-based rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Determine their positions to apply the SPLIT case rule.
3. Rearrange the B cards to balance their positions across the halves.
4. Output the modified queue.

## Retrieved Lessons
- **Key-Color Position-Based Rearrangement**: Rearrange two cards of the inspected color (B, G, or R) based on their positions in the queue when a key (K1, K2, or K3) is pressed.
- **SPLIT Case Handling**: When one card is in the left half (positions 1–3) and the other in the right half (positions 4–6), swap them to balance their positions (e.g., move the left card to position 3 and the right card to position 5).

## Execution Checklist
1. **Identify B Cards**: Locate both B cards in the current queue. In the initial queue: `G42 B35 R71 R7 G2 B95`, the B cards are at positions 2 (B35) and 6 (B95).
2. **Determine Case**: Check if the B cards are split (one in each half). Yes, B35 is in the left half (position 2), and B95 is in the right half (position 6).
3. **Apply SPLIT Rule**: Swap the B cards to balance their positions. Move B35 (position 2) to position 3 and B95 (position 6) to position 5.
4. **Rearrange Queue**: Update the queue with the new positions of the B cards. The modified queue becomes: `G42 R71 B35 R7 B95 G2`.

## Cautions
- The case (SPLIT) determines the rearrangement rule. Pressing K1 costs an action even if the queue remains unchanged.
- Ensure the same key and case (e.g., K1 with B cards) always use the same rearrangement rule.
- The final queue must match the predicted state based on the observed patterns in the retrieved skills.

Current observations and environment feedback always override this skill.