# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict four-tank water levels after opening a specified valve (V1/V2/V3) based on comparison cases (HIGH/EQUAL/LOW) and predefined delta vectors.

## Possible Strategies
1. Identify valve assignment (V1: A-B, V2: B-C, V3: C-D)
2. Compare assigned tanks to determine comparison case (HIGH, EQUAL, LOW)
3. Retrieve delta vector from rule table (valve + comparison case)
4. Apply delta vector to all four tanks simultaneously
5. Clamp negative values to zero

## Retrieved Lessons
- **state-prediction-tk08-h06**: Confirms V2 HIGH case uses delta [0, +1, -1, 0] (B increases, C decreases)
- **state-prediction-tk08-h15**: Shows V2 HIGH case may involve A changes, but clamping resolves discrepancies
- **state-prediction-tk08-h01**: Demonstrates consistent delta application across all tanks

## Execution Checklist
1. **Identify Valve**: Confirm V2 is assigned to B-C comparison
2. **Determine Comparison Case**: Verify B (6) > C (1) → HIGH
3. **Retrieve Delta Vector**: Use [0, +1, -1, 0] for V2 HIGH (from h06)
4. **Apply Delta**:
   - A: 0 + 0 = 0
   - B: 6 + 1 = 7
   - C: 1 - 1 = 0
   - D: 5 + 0 = 5
5. **Clamp Negatives**: No negatives in this case

## Cautions
- Conflicting delta vectors in retrieved skills may require prioritizing most specific rules (e.g., h06 over h15)
- Always clamp negative values to zero after applying delta
- Verify valve assignment matches current action (V2 = B-C comparison)
- Assume rule table is consistent across all instances

Current observations and environment feedback always override this skill.