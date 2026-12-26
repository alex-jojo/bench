# Valve Effect Prediction for TK04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve (V1/V2/V3) using comparison-based rules from observed trajectories.

## Possible Strategies
1. Identify the valve's connected tank pair (V1=A-B, V2=B-C, V3=C-D)
2. Compare the left and right tank levels to determine state (HIGH/LOW/EQUAL)
3. Apply the valve-specific change rules from trajectory H17:
   - V3 HIGH: C-1, D+1 (others unchanged)
4. Clamp any negative levels to 0

## Retrieved Lessons
- tank-comparison-based-valve-effect: Provides core logic for determining comparison states between connected tanks
- state-prediction-tk04-h17: Confirms V3 HIGH results in C-1 and D+1 with no changes to A/B

## Execution Checklist
1. Confirm valve is V3 and connected tanks are C (6) and D (3)
2. Verify comparison state is HIGH (C > D)
3. Apply rule: C = max(6-1, 0) = 5, D = 3+1 = 4
4. Leave A and B unchanged at 2 and 3 respectively
5. Final levels: [2, 3, 5, 4]

## Cautions
- Only applies to V3 HIGH state as observed in trajectory H17
- Does not assume changes to tanks not connected to the valve
- Negative levels are clamped to 0 as per original observations
- Untested scenarios (e.g., V3 HIGH with different initial levels) require validation

Current observations and environment feedback always override this skill.