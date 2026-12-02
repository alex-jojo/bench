# Predict K3 Queue State with G Inspection and BOTH_LEFT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 with G color inspection and BOTH_LEFT positional case.

## Possible Strategies
Apply standardized color-position rearrangement rules for G cards based on BOTH_LEFT case when pressing K3.

## Retrieved Lessons
- **color-position-rearrangement**: Move both G cards to positions 4-6 when in BOTH_LEFT case.
- **state-prediction-q05-h06**: For K3, when both G cards are in the left half, pressing K3 moves them to the right half.
- **state-prediction-q05-h10**: Pressing K3 on BOTH_LEFT swaps G cards to the left, arranging them adjacently in the first two positions (conflicting, but overridden by specific color rules).

## Execution Checklist
1. **Identify G cards**: Current queue has G17 (position 1) and G2 (position 3).
2. **Determine positional state**: Both G cards are in positions 1-3 → BOTH_LEFT.
3. **Apply rearrangement rule**: Move both G cards to positions 4-6.
4. **Predict new queue**:
   - Original positions: [G17, R84, G2, B60, B35, R34]
   - After moving G17 and G2 to positions 4 and 5:
     - New queue: [R84, B60, B35, G17, G2, R34]
5. **Cost one action** regardless of queue change.

## Cautions
- Action cost applies even if queue remains unchanged.
- Positional case classification must match exact criteria.
- Color inspection mapping must align with K3's G assignment.

Current observations and environment feedback always override this skill.