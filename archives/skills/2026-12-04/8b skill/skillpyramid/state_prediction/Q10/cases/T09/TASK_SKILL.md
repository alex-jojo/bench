# Predict K3 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (R) with BOTH_RIGHT position case.

## Possible Strategies
1. Identify the target color (R) for K3
2. Verify the position case (BOTH_RIGHT) for R cards
3. Apply the rearrangement rule for R in BOTH_RIGHT configuration
4. Predict the resulting queue state

## Retrieved Lessons
- **position-based-card-rearrangement**: When cards are in BOTH_RIGHT, move both to the left half (positions 1–3)
- **state-prediction-q10-h08**: For K3 (R) in BOTH_RIGHT, the rule is to move both cards to the left half
- **state-prediction-q10-h11**: The same key-case pair follows consistent rearrangement logic

## Execution Checklist
1. **Verify color mapping**: K3 → R (confirmed)
2. **Identify R cards**: R56 (position 4), R26 (position 6) → BOTH_RIGHT case (positions 4–6)
3. **Apply rearrangement rule**: Move both R cards to the left half (positions 1–3)
4. **Predict new positions**:
   - R56 (position 4) → position 2
   - R26 (position 6) → position 4
   - Shift existing left half cards (G73, B20, G10) to the right
5. **Final queue**: [G73, R56, B20, R26, G10, B91]

## Cautions
- Ensure position case classification is accurate
- Account for action cost even with no visible change
- Verify color-key mapping consistency
- The same key-case pair follows the same rearrangement logic