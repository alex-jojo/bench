# Track Toggle Prediction for K1

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after pressing K1 (AB inspection pair) based on initial state and toggle logic

## Possible Strategies
1. Identify inspection pair AB for K1
2. Check if AB track exists in initial state
3. Apply toggle logic: remove if present, add if absent
4. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r05-h01: Direct relationship (track exists) triggers removal of the inspection pair track
- From toggle-inspection-pair-track: Core logic for toggling inspection pair tracks based on relationship state
- From state-prediction-r05-h07: Edge case handling for inspection pair operations, though no specific K1 edge cases observed here

## Execution Checklist
1. Verify initial track state contains AB (direct relationship)
2. Apply toggle logic: remove AB track
3. Confirm no other tracks are modified (only AB is toggled)
4. Maintain all other tracks: AD, AE, BC, BD, BE, CE

## Cautions
- Toggle behavior depends on initial state; same button may have different effects in different states
- Must verify initial presence of AB track before applying toggle
- Does not account for potential indirect connections affecting classification (though AB is directly present here)

Current observations and environment feedback always override this skill.