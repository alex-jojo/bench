# Predict K3 Rearrangement for Q09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (color G) with a BOTH_RIGHT position case using color-specific rearrangement rules.

## Possible Strategies
1. Confirm G cards are in BOTH_RIGHT positions (positions 4-6)
2. Apply K3's rearrangement rule for BOTH_RIGHT case
3. Generate next_state by reordering cards according to rule

## Retrieved Lessons
- **state-prediction-q09-h04**: For K3 (G) in BOTH_RIGHT, move the leftmost G card to position 2
- **position-based-rearrangement**: Framework for identifying position cases and applying standardized movement rules

## Execution Checklist
1. **Confirm Position Case**: Verify G cards (G81, G70) are in positions 5 and 6 (BOTH_RIGHT)
2. **Apply Rule**: Move leftmost G card (G81 at position 5) to position 2
3. **Generate Next State**: Rearrange queue by placing G81 at position 2 while maintaining other card positions

## Cautions
- Assumes rule table availability for K3's BOTH_RIGHT case
- Requires accurate position case detection
- Actions that leave the queue unchanged still cost an action
- No action_space commands available for execution

Current observations and environment feedback always override this skill.