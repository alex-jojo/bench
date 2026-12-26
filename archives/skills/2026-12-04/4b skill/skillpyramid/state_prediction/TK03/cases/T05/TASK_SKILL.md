# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve based on comparisons between its connected tanks, applying predefined rules for HIGH, EQUAL, and LOW comparisons.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A/B, V2: B/C, V3: C/D)
2. Evaluate the comparison result (HIGH if left > right, EQUAL if equal, LOW if left < right)
3. Apply the valve's predefined level changes based on the comparison
4. Clamp negative values to zero after simultaneous updates

## Retrieved Lessons
- **V1 (A/B)**: 
  - HIGH (A > B): A increases by +1, B remains unchanged
  - EQUAL (A == B): Both A and B increase by +1
  - LOW (A < B): B increases by +1, A remains unchanged
- **V2 (B/C)**: 
  - HIGH (B > C): C increases by +1, B remains unchanged
  - EQUAL (B == C): Both B and C increase by +1
  - LOW (B < C): B increases by +1, C remains unchanged
- **V3 (C/D)**: 
  - HIGH (C > D): D increases by +1, C remains unchanged
  - EQUAL (C == D): C decreases by -1, D remains unchanged
  - LOW (C < D): C increases by +1, D remains unchanged

## Execution Checklist
1. **Valve Identification**: Confirm valve type (V1: A/B, V2: B/C, V3: C/D)
2. **Comparison Evaluation**: 
   - For V1: Compare A (6) and B (2) → A > B → HIGH
   - For V2: Compare B and C
   - For V3: Compare C and D
3. **Level Updates**:
   - V1 (HIGH): A increases by +1 → 6 → 7, B remains 2
   - Other tanks (C, D) remain unchanged
4. **Clamping**: Ensure all values ≥ 0 (no changes needed here)
5. **Validation**: Verify changes align with observed patterns

## Cautions
- Only one valve is active at a time
- Changes are applied simultaneously to all affected tanks
- Unverified cases (e.g., V3 LOW) require further data
- Tank levels cannot drop below zero
- Conflicting rules (e.g., V2 HIGH affecting D instead of B/C) may indicate data inconsistencies

Current observations and environment feedback always override this skill.