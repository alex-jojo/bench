# Predict K3 Split Case Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 with a split color case (BOTH_LEFT/BOTH_RIGHT/SPLIT) based on observed rearrangement patterns.

## Possible Strategies
1. Identify the positions of both B cards in the current queue.
2. Classify the position case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
3. Apply K3's split case rule: move the left B card to position 1 and the right B card to position 4.
4. Generate the predicted queue state by rearranging the cards accordingly.

## Retrieved Lessons
- **Color-Position Based Rearrangement Schema**: For K3 split case, move left B card to position 1 and right B card to position 4.
- **State Prediction Q03-H16**: Confirms K3 split case rearrangement by moving left card to position 5, but this conflicts with the schema. Prioritize schema rules for consistency.
- **State Prediction Q03-H10**: Provides evidence that K3 split case moves left B to position 2, but this is inconsistent with other rules.

## Execution Checklist
1. **Identify B Card Positions**: Current queue has B55 (position 3) and B12 (position 6).
2. **Classify Case**: One B in left half (position 3), one in right half (position 6) → SPLIT.
3. **Apply Rule**: Move left B (position 3) to position 1, right B (position 6) to position 4.
4. **Generate New Queue**:
   - Position 1: B55 (from position 3)
   - Position 2: R27 (original position 1)
   - Position 3: G45 (original position 2)
   - Position 4: B12 (from position 6)
   - Position 5: R55 (original position 4)
   - Position 6: G99 (original position 5)

## Cautions
- Assumes consistent rule application; actual behavior may vary if the environment introduces exceptions.
- Conflicts exist between retrieved skills (e.g., state-prediction-q03-h16 suggests moving left B to position 5). Prioritize the schema's rule for consistency.
- Verify the predicted queue against environment feedback to ensure accuracy.