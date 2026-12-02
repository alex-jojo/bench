# Valve Level Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparison rules between connected tanks.

## Possible Strategies
1. Verify the comparison between the valve's assigned tanks (A-B for V1, B-C for V2, C-D for V3)
2. Apply the valve's fixed change pattern based on the comparison result
3. Calculate new levels with zero-flooring for negative values

## Retrieved Lessons
- For V1 (A & B): 
  - LOW (A < B): B decreases by 1
  - EQUAL (A = B): A increases by 1, B decreases by 1
  - HIGH (A > B): B increases by 1
- All changes occur simultaneously
- Clamp values to zero if negative

## Execution Checklist
- Confirm valve action (V1, V2, or V3)
- Verify comparison between assigned tanks (A-B for V1)
- Apply V1's LOW rule: B decreases by 1
- Ensure all values remain non-negative

## Cautions
- Only apply V1's rules when comparison is LOW
- Ensure no other valves are active
- Verify zero-flooring for all tanks

Current observations and environment feedback always override this skill.