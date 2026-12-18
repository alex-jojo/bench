# K3-B Color Rearrangement Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Apply key-specific rearrangement rules for K3 (color B) based on position case (BOTH_LEFT) to transform the current queue state.

## Possible Strategies
1. Identify positions of both B cards in the current queue.
2. Apply the BOTH_LEFT rearrangement rule for K3, which moves the right B card to position 6 while keeping the left B card in its original position.
3. Generate the next_state by reordering the cards according to the rule.

## Retrieved Lessons
- **card-position-based-rearrangement**: Use position-specific transformation logic for BOTH_LEFT cases.
- **state-prediction-q08-h18**: K3 (B) in BOTH_LEFT follows the shared rule of moving the right card to position 6.
- **state-prediction-q08-h01**: Key-specific rules override shared logic when explicitly defined.

## Execution Checklist
1. **Identify B Card Positions**: 
   - Current queue: [R45, B67, B75, G89, G59, R25]
   - B cards are at positions 2 (B67) and 3 (B75) → BOTH_LEFT case.

2. **Apply BOTH_LEFT Rule for K3**:
   - Move the right B card (position 3: B75) to position 6.
   - Keep the left B card (position 2: B67) in place.

3. **Generate next_state**:
   - Original positions 1-6: [R45, B67, B75, G89, G59, R25]
   - After moving B75 to position 6: [R45, B67, G89, G59, R25, B75]

## Cautions
- Assumes consistent rearrangement rules for K3 across states.
- Requires accurate initial position identification.
- If B cards are not in BOTH_LEFT, this rule does not apply.