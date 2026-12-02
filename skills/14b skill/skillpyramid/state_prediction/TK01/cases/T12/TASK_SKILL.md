# Valve Effect Prediction for V3 (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V3 when tanks C and D are equal.

## Possible Strategies
1. Identify V3's connected tanks (C and D)
2. Apply the EQUAL comparison rule for V3: increase D by 1
3. Leave non-connected tanks (A and B) unchanged
4. Clamp any negative values to zero (not needed in this case)

## Retrieved Lessons
- From state-prediction-tk01-h10: "V3 (C vs D): EQUAL → D increases by 1"
- From state-prediction-tk01-h12: "V3 (C-D): EQUAL → D increases by 1"
- From valve-action-abstraction-tk01: Changes are applied atomically to all tanks

## Execution Checklist
1. Confirm valve action is V3
2. Verify comparison state is EQUAL between C and D
3. Apply changes:
   - C: 0 (no change)
   - D: +1 (increase by 1)
   - A: 0 (no change)
   - B: 0 (no change)
4. Ensure no tank level falls below zero

## Cautions
- No explicit rules exist for V3-EQUAL in the provided context
- Assumes patterns from retrieved skills apply to this case
- Non-connected tanks (A and B) remain unchanged by default

Current observations and environment feedback always override this skill.