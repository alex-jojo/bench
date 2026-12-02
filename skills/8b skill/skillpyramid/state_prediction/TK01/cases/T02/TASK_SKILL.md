# Valve State Prediction (TK01-H01)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a specified valve using comparison-based adjustments between connected tanks.

## Possible Strategies
1. Identify the valve (V1/V2/V3) and its connected tanks (A/B for V1, B/C for V2, C/D for V3)
2. Compare the connected tanks' levels before the valve opens
3. Apply adjustments based on comparison type (LOW/EQUAL/HIGH) using standardized rules
4. Clamp values to ensure no tank level drops below zero

## Retrieved Lessons
- Use the valve-comparison-adjustment skill for standardized adjustments
- Only the specified valve is active; other valves remain inactive
- Adjustments apply simultaneously to connected tanks
- No tank level can fall below zero

## Execution Checklist
- Verify the comparison type (LOW/EQUAL/HIGH) between connected tanks
- Apply adjustments: 
  - LOW (left < right): decrease left tank by 1, increase right tank by 1
  - EQUAL (left == right): increase right tank by 1
  - HIGH (left > right): increase left tank by 1
- Ensure all changes happen simultaneously
- Clamp values to minimum zero if necessary
- Confirm only the specified valve's adjustment logic is applied

## Cautions
- Ensure comparison is evaluated between correct tank pairs
- Apply all changes simultaneously
- Clamp results to minimum zero
- Verify only the specified valve is active

Current observations and environment feedback always override this skill.