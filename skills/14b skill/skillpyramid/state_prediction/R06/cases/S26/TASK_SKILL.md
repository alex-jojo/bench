# Track State Toggle Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the complete track map after a single button press, considering the initial track configuration and the button's assigned inspection pair.

## Possible Strategies
1. Classify the relationship between the inspection pair stations in the initial state (direct, indirect, disconnected)
2. Apply the toggle operation (add/remove) for the inspection pair's track
3. Maintain all other tracks unchanged

## Retrieved Lessons
- From state-prediction-r06-h02: K1's effect varies but aligns with goal progress (adds CD when AB is absent, adds AB when CD is absent)
- From state-prediction-r06-h04: K1 adds CD when AB is indirect (no direct AB track)
- From state-prediction-r06-h18: K1 toggles AB track directly (adds when absent, removes when present)

## Execution Checklist
1. **Classify Initial Relationship** for inspection pair AB:
   - Direct (AB track exists in initial state)
2. **Apply Toggle Operation** for K1 (AB pair):
   - Remove AB track (since it exists in initial state)
3. **Maintain Other Tracks** unchanged: AC, AD, AE, BC, BD, CD

## Cautions
- Button effects depend on initial relationship state (direct/indirect/disconnected)
- Conflicting observations in retrieved skills suggest K1 may have conditional behavior (add CD when AB is absent, toggle AB when present)
- Always verify the initial state before applying toggle operations

Current observations and environment feedback always override this skill.