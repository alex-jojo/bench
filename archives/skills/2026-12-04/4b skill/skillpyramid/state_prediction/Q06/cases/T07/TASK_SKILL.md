# Key-Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 with color G and positional case BOTH_RIGHT.

## Possible Strategies
1. Map K1 to color G based on inspection_colors.
2. Identify both G cards in the current queue: G61 (position 5) and G2 (position 6).
3. Verify positional case: BOTH_RIGHT (both in positions 4–6).
4. Apply rearrangement rule for BOTH_RIGHT: move both G cards to the left half (positions 1–3).
5. Predict the resulting queue after rearrangement.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrangement depends on color and positional case (BOTH_LEFT/BOTH_RIGHT/SPLIT).
- **state-prediction-q06-h03**: BOTH_RIGHT cards are moved to the left half.
- **state-prediction-q06-h02**: Color-specific swaps occur regardless of position, but positional cases override this.

## Execution Checklist
- Confirm the color assigned to K1 is G.
- Locate both G cards in the queue.
- Verify they are in positions 4–6 (BOTH_RIGHT).
- Move both G cards to positions 1–3 (left half).
- Adjust other cards to maintain the six-card ID sequence.

## Cautions
- Assume the queue remains unchanged if cards are already in correct positions.
- If cards are not in expected positions, adjust the rearrangement logic.
- Current observations and environment feedback always override this skill.