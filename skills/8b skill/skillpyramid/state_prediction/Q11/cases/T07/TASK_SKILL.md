# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K2 with a SPLIT color case by applying color-position swap rules for Green (G) cards.

## Possible Strategies
1. Identify the positions of both G cards in the current queue.
2. Confirm the SPLIT case (one card in left half, one in right half).
3. Apply the color-position swap rule for K2/G SPLIT case: move the right-half G card to the left half, inserting it immediately before the left card's original position.

## Retrieved Lessons
- **color-position-swap**: For SPLIT cases, move the right-half card to the left half, maintaining order.
- **state-prediction-q11-h03**: Demonstrates that pressing K2 in SPLIT case moves the right card to the left half (e.g., G at positions 2 and 6 → right card moves to position 4).
- **state-prediction-q11-h16**: Explicitly states that K2/G SPLIT case has no effect, but this conflicts with other evidence.

## Execution Checklist
1. **Identify G cards**: Current queue has G11 (position 1) and G31 (position 5) → SPLIT case.
2. **Apply SPLIT rule**: Move right-half G31 (position 5) to left half, inserting it immediately before the left card's original position (position 1). This places G31 at position 2.
3. **Predict new queue**: 
   - Original: [G11, R53, B53, B56, G31, R70]
   - After swap: [G11, G31, R53, B53, B56, R70]

## Cautions
- Conflicting rules exist (state-prediction-q11-h16 claims no effect, but examples in state-prediction-q11-h03 show movement). Prioritize the color-position-swap rule for consistency with observed examples.
- Ensure the right card is moved to the left half, not both cards.
- Verify the new queue configuration matches the expected SPLIT-to-left-half transformation.