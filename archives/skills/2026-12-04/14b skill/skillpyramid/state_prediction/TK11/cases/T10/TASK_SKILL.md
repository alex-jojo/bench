# Valve Action Prediction for TK11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels [A, B, C, D] after opening a valve (V1, V2, or V3) based on comparison states (HIGH, EQUAL, LOW) between assigned tanks.

## Possible Strategies
1. Identify valve-tanks mapping (V1: A-B, V2: B-C, V3: C-D)
2. Compare target tanks to determine state (HIGH, EQUAL, LOW)
3. Apply rule-based adjustments for the valve-comparison state
4. Clamp levels to 0 if negative

## Retrieved Lessons
- **valve-action-rules-based-on-tank-comparisons**: Provides schema for comparison-based adjustments (e.g., V2 HIGH → D-1)
- **state-prediction-tk11-h08**: Confirms V2 HIGH → D-1, with no other tank changes
- **state-prediction-tk11-h14**: Validates V2 HIGH → D-1 with no other tank modifications

## Execution Checklist
1. **Identify Valve Pair**: For V2, compare B (8) and C (5)
2. **Determine Comparison State**: B (8) > C (5) → HIGH
3. **Apply Rule-Based Changes**:
   - V2 HIGH → D decreases by 1
   - All other tanks remain unchanged
   - Clamp levels: D = max(4 - 1, 0) = 3
4. **Calculate New Levels**:
   - A: 4 (unchanged)
   - B: 8 (unchanged)
   - C: 5 (unchanged)
   - D: 3 (adjusted)

## Cautions
- Rules are instance-specific and derived from observed trajectories
- Assumes no simultaneous valve interactions
- Zero-flooring only applies to D in this case

Current observations and environment feedback always override this skill.