# Predict K3 Green Rearrangement (BOTH_RIGHT)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (Green) with BOTH_RIGHT positional case, applying color-specific rearrangement rules.

## Possible Strategies
1. Identify G card positions in the current queue
2. Confirm BOTH_RIGHT case (positions 4-6)
3. Apply the rearrangement rule for K3 (Green) in BOTH_RIGHT context

## Retrieved Lessons
- **state-prediction-q01-h06**: Pressing a key swaps both cards of its color. 
- **color-positioned-card-rearrangement**: BOTH_RIGHT cases require position-specific rules.
- **state-prediction-q01-h17**: K3 (Green) in BOTH_RIGHT swaps the two Green cards.

## Execution Checklist
- **State Check 1**: Verify current queue has G cards in positions 4-6 (positions 4: G12, position 6: G58)
- **Action**: Press K3 (Green)
- **State Check 2**: Confirm G cards swap positions (G12 → position 6, G58 → position 4)

## Cautions
- Assumes consistent rule for K3 in BOTH_RIGHT (swap cards)
- Requires correct initial position case identification
- No action needed as this is a prediction task

Current observations and environment feedback always override this skill.