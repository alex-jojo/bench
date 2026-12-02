# Key-Press-Color-Position-Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue after pressing K2 with color R and position case BOTH_LEFT.

## Possible Strategies
1. Identify the two R cards in the queue.
2. Determine their positions (both in first half).
3. Apply K2's rule for BOTH_LEFT: swap to positions 3 and 5.
4. Execute the rearrangement.

## Retrieved Lessons
- **state-prediction-q07-h15**: Identifies color cards and applies rearrangement rules.
- **key-press-color-position-adjustment**: Defines color-specific rules for position cases.
- **state-prediction-q07-h11**: Ensures consistent execution of color-specific patterns.

## Execution Checklist
1. **Locate R cards**: R43 (pos 1), R85 (pos 2).
2. **Determine position case**: BOTH_LEFT (both in positions 1–3).
3. **Apply K2 rule**: Swap R cards to positions 3 and 5.
4. **Rearrange queue**:
   - R43 → pos 3
   - R85 → pos 5
   - New queue: [R43, R85, R43, G69, R85, G31]

## Cautions
- Position case is based on original positions, not new ones.
- Ensure color-specific rules are applied consistently.
- Verify the final queue has six distinct cards with correct color counts.