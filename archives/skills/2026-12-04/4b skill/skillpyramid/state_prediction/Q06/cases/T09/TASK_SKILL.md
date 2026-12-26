# Key-Color-Position Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K1 with color G and positional case BOTH_RIGHT.

## Possible Strategies
1. Identify the color (G) assigned to K1.
2. Locate both G cards in the current queue (positions 4 and 6).
3. Apply the BOTH_RIGHT rule: move both G cards to the left half (positions 1–3).
4. Rearrange the queue by swapping the G cards with existing cards in the left half.

## Retrieved Lessons
- **key-color-position-rearrangement**: Rearrange cards based on color and position (BOTH_RIGHT → left half).
- **state-prediction-q06-h07**: Color-specific swaps when cards are in the same half.

## Execution Checklist
- **Confirm inspection color**: K1 → G.
- **Locate both G cards**: Positions 4 (G38) and 6 (G29).
- **Verify positional case**: BOTH_RIGHT (both in 4–6).
- **Apply rearrangement rule**: Move G cards to left half (positions 1–3).
- **Rearrange queue**: Swap G cards with existing cards in the left half.

## Cautions
- Assumes consistent rearrangement rules across key-color-case combinations.
- May require adjustment if environmental feedback contradicts expectations.
- The exact mechanics of rearrangement (e.g., swapping, moving to ends) may vary but are determined by the color and positional state.

Current observations and environment feedback always override this skill.