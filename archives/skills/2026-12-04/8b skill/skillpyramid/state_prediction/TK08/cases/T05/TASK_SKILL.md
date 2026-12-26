# Valve Comparison Effects for V3 HIGH

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank level changes when opening V3 with HIGH comparison between C and D.

## Possible Strategies
1. Confirm C>D comparison (7>4)
2. Apply V3's fixed change pattern (C+1, D-1)
3. Calculate new levels with zero clamping

## Retrieved Lessons
- V3 (C&D) HIGH: C increases by 1, D decreases by 1
- Only V3 affects tanks (no other valves active)
- Clamp values to zero if negative (not needed here)

## Execution Checklist
- Verify C (7) > D (4) before applying changes
- Increase C by 1: 7 → 8
- Decrease D by 1: 4 → 3
- Confirm A (9) and B (3) remain unchanged
- Ensure all values ≥ 0 (already satisfied)

## Cautions
- No other valves are active
- No need for clamping in this case
- Comparison direction must be verified before applying effects

Current observations and environment feedback always override this skill.