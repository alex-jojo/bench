# Predict Queue After K1 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (G) with a SPLIT position case, applying the defined rearrangement rules.

## Possible Strategies
1. Confirm the SPLIT case for G cards in the current queue.
2. Identify the positions of both G cards (G42 at position 2, G81 at position 4).
3. Apply the K1 SPLIT rule: move left G (position 2) to position 2 (no change) and move right G (position 4) to position 6.
4. Adjust the queue by shifting affected cards to maintain order.

## Retrieved Lessons
- **position-case-detection-and-rearrangement**: K1 SPLIT rule specifies moving left G to position 2 and right G to position 6.
- **state-prediction-q10-h11**: Confirms K1 SPLIT transformation logic for G cards.

## Execution Checklist
1. **Verify SPLIT Case**: Confirm G cards are in positions 2 (left half) and 4 (right half).
2. **Apply K1 SPLIT Rule**: 
   - Left G (position 2) remains at position 2.
   - Right G (position 4) moves to position 6.
3. **Reorder Queue**:
   - Original queue: [R75, G42, R80, G81, B51, B97]
   - After moving G81 to position 6: [R75, G42, R80, B51, B97, G81]

## Cautions
- Assumes predefined rules for K1 SPLIT case.
- Requires accurate position detection; errors in case classification may lead to incorrect transformations.