# Predict Queue After K2 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K2 (blue) with a split positional case, applying color-specific rearrangement rules.

## Possible Strategies
1. Confirm the split case for blue cards (one in left half, one in right half).
2. Identify the positions of both blue cards in the current queue.
3. Apply the split case rule for K2 (blue) to rearrange the queue.

## Retrieved Lessons
- **state-prediction-q01-h17**: For K2 (blue) in split case, pressing the key swaps the two blue cards. Example: B cards at positions 1 and 6 swapped to positions 6 and 1.
- **state-prediction-q01-h06**: Pressing a key swaps the two cards of its color regardless of position, but split cases may have specific rules.
- **color-positioned-card-rearrangement**: Split case requires identifying the positional context and applying the corresponding rule.

## Execution Checklist
- **Confirm Split Case**: Verify one blue card is in positions 1–3 (left half) and the other in 4–6 (right half).  
  - Current queue: B48 (position 3) and B45 (position 6) → Split case confirmed.
- **Identify Target Cards**: Locate both blue cards (B48 at position 3, B45 at position 6).
- **Apply Split Rule for K2**: Swap the two blue cards.  
  - Result: B45 moves to position 3, B48 moves to position 6.
- **Final Queue**: [G70, G27, B45, R23, R80, B48]

## Cautions
- Assumes consistent behavior for K2 in split cases; verify card IDs before rearrangement.
- If the split rule differs (e.g., moving right card to end), the outcome may vary. Current evidence supports swapping.
Current observations and environment feedback always override this skill.