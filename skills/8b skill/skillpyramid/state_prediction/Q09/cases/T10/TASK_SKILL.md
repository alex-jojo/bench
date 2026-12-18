# Predict Queue After K1 Press with Split Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K1 (Red) with a split position case using color-specific rearrangement rules.

## Possible Strategies
1. Identify the positions of both Red cards in the current queue.
2. Confirm the split case (one card in first three positions, one in last three).
3. Apply the rule for K1 (R) in split case: move the left Red card one position to the right.
4. Generate the new queue order based on the rearrangement.

## Retrieved Lessons
- **state-prediction-q09-h20**: For K1 (R) - SPLIT, move the left R card one position to the right. Example: R at positions 1 and 5 → R moves from 1 to 2.
- **state-prediction-q09-h16**: For K1 (R) - SPLIT, move both Red cards to the right by one position. Example: R at positions 2 and 4 → both move right.
- **state-prediction-q09-h02**: For K1 (R) - SPLIT, move the left R card to the next position in the right half. Example: R at positions 2 and 6 → left R moves to 3.

## Execution Checklist
1. **Identify Red Card Positions**: Current queue is [R96, B84, B40, R66, G37, G4]. Red cards are at positions 1 (R96) and 4 (R66).
2. **Confirm Split Case**: One Red card in positions 1-3 (R96 at pos1), one in 4-6 (R66 at pos4).
3. **Apply Rule for K1 (R) - SPLIT**: Move the left Red card (R96 at pos1) one position to the right (pos2).
4. **Generate New Queue**: 
   - Move R96 from pos1 to pos2.
   - Shift B84 (originally at pos2) to pos3.
   - Keep other cards in place.

## Cautions
- Ensure movement rules are applied consistently for K1 (R) in split cases.
- Actions that leave the queue unchanged still cost an action.
- Verify card positions match expected rearrangement patterns for the identified case.

Current observations and environment feedback always override this skill.