# Predict Queue After K3 Press (SPLIT Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue configuration after pressing K3 (which inspects color G) when the SPLIT case applies (one G card in left half, one in right half).

## Possible Strategies
1. Identify the two G cards in the current queue.
2. Confirm they are in a SPLIT configuration (one in positions 1-3, one in 4-6).
3. Apply the K3-specific rearrangement rule for SPLIT case (swap positions 3 and 6 based on retrieved skill state-prediction-q07-h02).

## Retrieved Lessons
- **color-positional-rearrangement**: Determines spatial distribution and applies case-specific transformations.
- **state-prediction-q07-h02**: For K3 (G) in SPLIT case, swap positions 3 and 6.

## Execution Checklist
1. **Identify G cards**: Locate both G cards in the current queue (G23 at position 1, G10 at position 5).
2. **Verify SPLIT case**: Confirm one G card is in positions 1-3 (G23 at position 1), and the other is in positions 4-6 (G10 at position 5).
3. **Apply K3 rule for SPLIT**: Swap the cards in positions 3 and 6 (B30 and B82).

## Cautions
- The rule for K3/SPLIT is fixed (swap positions 3 and 6) regardless of the color of cards in those positions.
- This action does not directly affect the G cards' positions but alters other cards in the queue.
- Ensure the same key and case always use the same rearrangement rule as specified in retrieved skills.

Current observations and environment feedback always override this skill.