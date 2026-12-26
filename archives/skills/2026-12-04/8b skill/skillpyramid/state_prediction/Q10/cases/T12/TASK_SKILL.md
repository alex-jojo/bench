# K2 Split Color Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (blue) with a split case (one blue card in each half) based on position-based rearrangement rules.

## Possible Strategies
1. Identify blue card positions in the current queue.
2. Apply the split case rule for K2: move the left card to the right half, leaving the right card in place.
3. Predict the new queue configuration based on the rearrangement.

## Retrieved Lessons
- **position-based-card-rearrangement**: For split cases, move the left card to the right half while keeping the right card in place.
- **state-prediction-q10-h13**: K2 split case specifically requires moving the left blue card to the right half.
- **state-prediction-q10-h19**: General split case logic applies to K2, ensuring consistent behavior for the same key-case pair.

## Execution Checklist
1. **Identify Blue Cards**: Locate both blue cards in the queue.  
   - Current queue: `R93 B96 G52 G9 B50 R68`  
   - Blue cards: `B96` (position 2) and `B50` (position 5) → **SPLIT** case.

2. **Apply Split Rule for K2**:  
   - Move the left blue card (`B96` at position 2) to the right half (positions 4–6).  
   - Leave the right blue card (`B50` at position 5) in place.

3. **Predict New Queue**:  
   - Swap `B96` (position 2) with the first card in the right half (`G9` at position 4).  
   - Resulting queue:  
     `R93 G9 G52 B96 B50 R68`.

## Cautions
- Ensure the split case rule is applied consistently for K2 (B).  
- Verify the movement of the left card to the right half without altering the position of the right card.  
- This skill assumes the same key-case pair follows the same rearrangement logic.  
- Avoid applying this rule to untested cases (e.g., BOTH_LEFT or BOTH_RIGHT for K2).