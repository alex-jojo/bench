# Predict K3 Rearrangement for BOTH_RIGHT Case

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 when both B cards are in the right half (positions 4-6).

## Possible Strategies
1. Confirm B cards are in positions 4-6
2. Apply K3's BOTH_RIGHT rule: move left B card to position 2
3. Output the new queue configuration

## Retrieved Lessons
- **K3 BOTH_RIGHT Rule**: Move the left B card to position 2 (from state-prediction-q03-h10)
- **Position Case Classification**: Both B cards in positions 5 and 6 (from current queue)
- **Rearrangement Logic**: Cards between positions 2-5 shift right when a card is inserted at position 2

## Execution Checklist
- **Verify Position Case**: Confirm B cards are in positions 5 and 6 (current queue: B79 at 5, B78 at 6)
- **Apply Rule**: Move left B (B79 at position 5) to position 2
- **Adjust Queue**: 
  - Position 2 becomes B79
  - Cards at positions 2-5 shift right: R45 → 3, G13 → 4, R61 → 5
  - Final queue: [G15, B79, R45, G13, R61, B78]

## Cautions
- Assumes rule table availability for K3's BOTH_RIGHT case
- Requires accurate position case classification
- No fallback for unobserved cases (e.g., K3 BOTH_LEFT)
Current observations and environment feedback always override this skill.