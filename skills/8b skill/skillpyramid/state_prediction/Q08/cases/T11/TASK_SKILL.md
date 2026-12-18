# Predict Queue After K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color B) with a split case, applying position-based rearrangement rules.

## Possible Strategies
1. Identify positions of both B cards in the current queue.
2. Apply the split case rule for K3, which shifts both cards right while maintaining split positions.
3. Generate the new queue state after transformation.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformations (BOTH_LEFT/BOTH_RIGHT/SPLIT) to rearrange the queue.
- **state-prediction-q08-h18**: Apply key-specific rearrangement rules using card-position-based logic for K1 (G), K2 (R), and K3 (B).
- **state-prediction-q08-h06**: For K3 split case, shift both cards right, wrapping if needed.

## Execution Checklist
1. **Identify B Card Positions**:  
   - Current queue: [B77, G43, R54, B84, G16, R78]  
   - B cards at positions 1 (B77) and 4 (B84) → **SPLIT** case.

2. **Apply K3 Split Rule**:  
   - Move left B (position 1) to position 2.  
   - Move right B (position 4) to position 5.  
   - Wrap-around logic: If a card reaches the end of the second half (position 6), it wraps to the start of the first half (position 1).  

3. **Generate New Queue**:  
   - After transformation: [G43, B77, R54, G16, B84, R78]

## Cautions
- Assumes consistent application of K3's split case rule as demonstrated in state-prediction-q08-h06.
- Relies on accurate identification of card positions and case classification.
- No further actions are needed as the task is to predict the queue state after the press.