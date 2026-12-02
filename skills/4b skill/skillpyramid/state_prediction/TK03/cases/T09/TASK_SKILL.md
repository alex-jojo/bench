# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the levels of all four tanks after opening a single valve (V1/V2/V3) based on the comparison between its connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the active valve and its connected tanks (V1: A/B, V2: B/C, V3: C/D).
2. Compare the levels of the two connected tanks to determine the comparison result (HIGH, EQUAL, LOW).
3. Apply the valve's predefined rules for the comparison type to calculate changes for the two tanks.
4. Update all tank levels simultaneously, clamping values to ≥0.
5. Validate results against observed patterns and unverified cases.

## Retrieved Lessons
- **V2 (B/C) HIGH**: C increases by +1, B remains unchanged (confirmed in trajectory H04).
- **Valve effects are applied only to connected tanks** (A/B for V1, B/C for V2, C/D for V3).
- **Non-negative clamping**: All tank levels must remain ≥0 after adjustments.

## Execution Checklist
1. **Identify Valve**: Confirm the active valve (V2 in this case).
2. **Compare Tanks**: 
   - B = 9, C = 5 → B > C → COMPARISON: HIGH.
3. **Apply Valve Rules**: 
   - V2 HIGH: C increases by +1 (C = 5 → 6), B remains unchanged (B = 9).
4. **Update Levels**: 
   - A = 4 (unchanged), B = 9 (unchanged), C = 6, D = 7 (unchanged).
5. **Validate**: 
   - All values ≥0. No conflicting rules apply.

## Cautions
- Only the specified valve's effect is applied; other valves remain inactive.
- Use clamping to ensure no tank level drops below zero.
- Unverified cases (e.g., V2 EQUAL/LOW) require further data.
- Trajectory H04 confirms V2 HIGH affects only C, not B or D.

Current observations and environment feedback always override this skill.