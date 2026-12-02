# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (color B) with position case BOTH_LEFT, based on color-position rearrangement rules.

## Possible Strategies
1. Identify the two B cards in the current queue.
2. Verify their positions (both in the left half: positions 1–3).
3. Apply the rearrangement rule for BOTH_LEFT: move both B cards to the right half (positions 4–6).
4. Generate the resulting queue state.

## Retrieved Lessons
- **key-driven-color-position-rearrangement**: BOTH_LEFT → move cards to the right half.
- **state-prediction-q09-h09**: K2 (B) with BOTH_LEFT moves one card to the right, but the general rule applies consistently.
- **state-prediction-q09-h07**: BOTH_LEFT cards remain in the left half, but this conflicts with the general rule. The skill assumes consistent rule application for same key/case.

## Execution Checklist
1. **Locate B cards**: Current queue is [B3, G90, B80, G96, R52, R90]. B cards are at positions 1 and 3 (BOTH_LEFT).
2. **Apply rule**: Move both B cards to the right half (positions 4–6).
3. **Rearrange queue**: 
   - Original right half: [G96, R52, R90].
   - New right half: [B3, B80, G96].
   - Left half remains [G90, R52, R90].
4. **Output predicted queue**: [G90, R52, R90, B3, B80, G96].

## Cautions
- Assumes consistent rearrangement rules for same key/case combinations.
- Depends on position case definitions (BOTH_LEFT = positions 1–3).
- If the queue changes unexpectedly, recheck the position case and rule application.