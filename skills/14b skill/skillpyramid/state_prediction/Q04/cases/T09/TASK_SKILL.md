# Key-Press Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final queue state after pressing a key (K1, K2, K3) based on the inspected color's positional configuration (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. Identify the inspected color based on the key (K1=R, K2=G, K3=B)
2. Locate both cards of the inspected color in the queue
3. Classify their positions as BOTH_LEFT, BOTH_RIGHT, or SPLIT
4. Apply the key-specific rearrangement rule for the detected case
5. Compute the resulting queue state

## Retrieved Lessons
- **key-color-positional-rearrangement-schema**: Provides a framework for conditional logic governing key-activated card rearrangements based on color distribution and key selection.
- **state-prediction-q04-h11**: Confirms that when both B cards are in the right half (positions 4-6), pressing K3 shifts them to the left half (positions 3 and 4), maintaining their order. This rule was validated in H11 where B cards moved from positions 5 and 6 to 3 and 4, pushing previous cards to the right.
- **state-prediction-q04-h05**: Indicates that for K3 (B), when cards are SPLIT, the left B card moves to position 3 and the right B card to position 5. This was observed in H05 Step 3.

## Execution Checklist
1. **Identify inspected color**: For K3, the inspected color is B.
2. **Locate B cards**: In the current queue `[R17, G84, G21, B80, B31, R93]`, the B cards are at positions 4 (B80) and 5 (B31).
3. **Classify positional case**: Both B cards are in positions 4-6 → **BOTH_RIGHT**.
4. **Apply K3 rule for BOTH_RIGHT**:
   - Based on **state-prediction-q04-h11**, when both B cards are in the right half (positions 4-6), pressing K3 shifts them to the left half (positions 3 and 4), maintaining their order.
   - This means B80 (position 4) moves to position 3, and B31 (position 5) moves to position 4.
   - The cards previously in positions 3 (G21) and 4 (B80) are shifted to positions 5 and 6, respectively.
5. **Compute resulting queue**:
   - New positions:
     - Position 1: R17
     - Position 2: G84
     - Position 3: B80
     - Position 4: B31
     - Position 5: G21
     - Position 6: R93

## Cautions
- Rearrangement rules may vary between instances even for the same key/color combinations.
- Positional case classification must strictly follow the 1-3 (left) and 4-6 (right) boundaries.
- Budget constraints require precise single-step prediction without iterative testing.
- The rules for K3 when B cards are SPLIT or BOTH_LEFT are not fully confirmed and should be treated as provisional.

Current observations and environment feedback always override this skill.