# Predict Track Toggle for BE Pair (K3)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Track-state-prediction for button press K3 (BE pair) by toggling the BE track based on its current presence

## Possible Strategies
1. Check if BE track exists in current state
2. Toggle its presence (remove if present, add if absent)
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h07: Toggle logic for inspection pairs with edge case handling
- From toggle-inspection-pair-track: Core mechanism for track presence inversion
- From state-prediction-r05-h01: Relationship-based button press effects (direct → remove)

## Execution Checklist
1. Verify current track state contains BE (direct connection)
2. Execute toggle operation for BE pair (remove BE)
3. Confirm all other tracks (AB, AC, AE, BC, BD, CD, CE, DE) remain unchanged

## Cautions
- Same button may have different effects in different initial states
- Must verify current track presence before toggling
- Edge cases may involve adding intermediate tracks for disconnected pairs, but not applicable here

Current observations and environment feedback always override this skill.