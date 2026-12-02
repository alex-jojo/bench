# Key-Color Queue Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing a key (K1, K2, or K3) based on the color inspection and positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT).

## Possible Strategies
1. **Identify the Key Color**: Use the inspection_colors map to determine the color associated with the key (K1=R, K2=G, K3=B).
2. **Locate Cards**: Find both cards of the key's color in the current queue.
3. **Determine Positional Case**: Check if both cards are in the first half (BOTH_LEFT), second half (BOTH_RIGHT), or split (SPLIT).
4. **Apply Case-Specific Rule**: 
   - **BOTH_LEFT**: Swap the cards with the first and third positions.
   - **BOTH_RIGHT**: Swap the cards with the first and last positions.
   - **SPLIT**: Swap the cards between halves.
5. **Output Result**: Generate the predicted queue after applying the rule.

## Retrieved Lessons
- **Key-Color Queue Rearrangement**: Rearrangement rules depend on the key's color and positional case (BOTH_LEFT, BOTH_RIGHT, SPLIT).
- **State-Prediction-Q04-H07**: When both cards are in the second half (BOTH_RIGHT), pressing the key swaps them with the first and last positions of the queue.

## Execution Checklist
- **Confirm Key Color**: K1=R, K2=G, K3=B.
- **Locate R Cards**: Current queue: G83, B68, G92, B53, R13, R43 → R13 (position 5), R43 (position 6).
- **Determine Case**: Both R cards in positions 5 and 6 → BOTH_RIGHT.
- **Apply Rule**: Swap R13 (position 5) with first position (G83), and R43 (position 6) with last position (R43). Since R43 is already in the last position, it remains unchanged.
- **Resulting Queue**: [R13, B68, G92, B53, G83, R43].

## Cautions
- Assumes the case rule is consistent for the same key and case.
- Does not account for dynamic state changes not governed by the case rule.
- The action still costs a budget point even if the queue remains unchanged.