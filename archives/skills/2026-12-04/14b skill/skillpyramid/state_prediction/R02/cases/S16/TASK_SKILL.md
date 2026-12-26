# Track Toggle Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for railway track configurations after button presses, maintaining all non-inspection tracks

## Possible Strategies
1. Identify current state of inspection pair (AB for K1)
2. Apply toggle operation (add if absent, remove if present)
3. Maintain all other tracks unchanged
4. Classify relationship before toggle (direct/indirect/disconnected)

## Retrieved Lessons
- K1 consistently toggles AB track presence (add/remove) based on current state
- Other tracks remain unaffected by K1 presses
- Direct track presence classifies as "direct" relationship

## Execution Checklist
1. Check current presence of AB track in before state
2. Remove AB if present, add AB if absent
3. Keep all other tracks (AD, AE, BC, BD, BE, CE) unchanged
4. Classify AB relationship as "direct" since track exists

## Cautions
- Only AB track should be modified by K1 press
- All other tracks must remain in their original state
- Relationship classification is based on pre-press configuration
- Verify no conflicting rules from other buttons (K2/K3) affect this operation

Current observations and environment feedback always override this skill.