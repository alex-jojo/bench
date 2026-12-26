# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a single valve (V1, V2, or V3) based on the comparison between its assigned tanks and fixed four-tank changes.

## Possible Strategies
1. **Identify the active valve and comparison state** (e.g., V1 with LOW).
2. **Apply the valve's specific effect** based on the comparison (e.g., V1 in LOW: B decreases by 1, D increases by 1).
3. **Simultaneously update all four tanks** and clamp negative values to zero.

## Retrieved Lessons
- **V1 (A-B):** When A < B (LOW), B decreases by 1, D increases by 1 (state-prediction-tk08-h04).
- **V2 (B-C):** When B > C (HIGH), B increases by 1, C decreases by 1 (state-prediction-tk08-h07).
- **V3 (C-D):** When C < D (LOW), C decreases by 1, D increases by 1 (state-prediction-tk08-h15).

## Execution Checklist
1. **Determine the active valve** (V1, V2, or V3) and the comparison state (LOW, EQUAL, HIGH) between its assigned tanks.
2. **Apply the valve's effect**:
   - **V1 (A-B):**
     - If comparison is **LOW (A < B)**: B decreases by 1, D increases by 1.
     - If comparison is **EQUAL (A = B)**: A increases by 1, B decreases by 1.
     - If comparison is **HIGH (A > B)**: B increases by 1, A remains unchanged.
   - **V2 (B-C):**
     - If comparison is **HIGH (B > C)**: B increases by 1, C decreases by 1.
     - If comparison is **LOW (B < C)**: B decreases by 1, C increases by 1.
     - If comparison is **EQUAL (B = C)**: No change to B or C.
   - **V3 (C-D):**
     - If comparison is **LOW (C < D)**: C decreases by 1, D increases by 1.
     - If comparison is **HIGH (C > D)**: C increases by 1, D decreases by 1.
     - If comparison is **EQUAL (C = D)**: No change to C or D.
3. **Update all four tanks simultaneously**:
   - Apply the changes to the affected tanks.
   - Clamp any resulting tank levels to zero if negative.

## Cautions
- This skill relies on fixed four-tank changes observed in the data (e.g., V1 in LOW affects B and D).
- Unresolved cases (e.g., V2 in EQUAL/LOW, V3 in EQUAL/HIGH) may require further evidence.
- Current observations and environment feedback always override this skill.