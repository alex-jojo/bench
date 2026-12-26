# Queue Rearrangement Prediction for K3 Press

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the queue state after pressing K3 (inspection color R) when both R cards are in positions 1-3 (BOTH_LEFT branch)

## Possible Strategies
Apply key-specific rearrangement rules for K3 (R) with BOTH_LEFT branch type, using confirmed patterns from trajectory H05

## Retrieved Lessons
- card-position-rearrangement: General framework for color-based queue reorganization
- state-prediction-q12-h05: Confirmed that K3/BOTH_LEFT transforms [G78, R16, R17, B25, G73, B88] → [R17, G78, R16, B25, G73, B88]
- state-prediction-q12-h03: Establishes key-branch rule delegation pattern

## Execution Checklist
1. Confirm inspection color for K3 is R
2. Identify positions of both R cards in current queue
3. Verify branch type is BOTH_LEFT (positions 1-3)
4. Apply K3/BOTH_LEFT rule: 
   - New position 1 = original position 3
   - New position 2 = original position 1
   - New position 3 = original position 2
   - Positions 4-6 remain unchanged
5. Construct new queue state using this pattern

## Cautions
- Only applies to confirmed K3/BOTH_LEFT cases
- Requires exactly two R cards in positions 1-3
- Does not handle unconfirmed branch types or other keys
- Output depends on exact position mapping from H05 trajectory

Current observations and environment feedback always override this skill.