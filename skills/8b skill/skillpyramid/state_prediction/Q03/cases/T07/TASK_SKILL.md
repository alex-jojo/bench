# Predict K1 Green Rearrangement

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K1 (Green) when both green cards are in the right half (positions 4-6), applying color-specific positional rules.

## Possible Strategies
1. Confirm both G cards are in positions 4-6 (BOTH_RIGHT case)
2. Apply K1's rearrangement rule for green cards in the right half
3. Predict new queue state based on positional rules

## Retrieved Lessons
- **color-driven-positional-rearrangement**: Move color cards from right half to left half when in BOTH_RIGHT case
- **state-prediction-q03-h11**: For K1 in split cases, swap positions 1 and 3
- **state-prediction-q03-h14**: For K1 in BOTH_LEFT, move cards to positions 2-3 displacing first card to end

## Execution Checklist
1. **Verify Position Case**: Confirm G cards are in positions 4-6 (current queue: G12 at 4, G93 at 5)
2. **Apply Rule**: Move G cards to left half (positions 1-3) by swapping with first two positions of left half
3. **Predict New State**: 
   - Original left half: [R28, B26, R59]
   - After swap: [G12, G93, R28]
   - Remaining cards: B26, R59, B47
   - Final queue: [G12, G93, R28, B26, R59, B47]

## Cautions
- Assumes action space supports positional swaps
- Requires verified color position case before applying rules
- Unresolved cases for K1 in BOTH_LEFT or split configurations may require additional validation