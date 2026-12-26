# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of four tanks after opening a single valve (V1/V2/V3) based on the comparison between its two connected tanks (HIGH, EQUAL, LOW).

## Possible Strategies
1. Identify the valve being opened (V1: A/B, V2: B/C, V3: C/D)
2. Compare the two tanks connected to the valve
3. Apply the valve's predefined transformation rules based on the comparison
4. Update all affected tanks simultaneously, clamping values to ≥0

## Retrieved Lessons
- **V3 (C/D):** When comparison is HIGH (C > D), D increases by +1 and C remains unchanged (from state-prediction-tk03-h08)
- **V3 (C/D):** When comparison is LOW (C < D), C increases by +1 and D remains unchanged (from state-prediction-tk03-h08)
- **V3 (C/D):** When comparison is EQUAL, C decreases by -1 and D remains unchanged (from state-prediction-tk03-h08)

## Execution Checklist
1. **Identify Valve:** Confirm the valve being opened (V3 in this case)
2. **Compare Tanks:** 
   - C = 7, D = 3 → C > D → COMPARISON: HIGH
3. **Apply Rules:**
   - For V3 HIGH: D increases by +1, C remains unchanged
4. **Update Levels:**
   - A: 8 (unchanged)
   - B: 7 (unchanged)
   - C: 7 (unchanged)
   - D: 3 + 1 = 4
5. **Validate:** Ensure all values ≥ 0

## Cautions
- Only the specified valve is active; other valves have no effect
- Changes are applied simultaneously to all affected tanks
- Unverified cases (e.g., V3 HIGH) may require further data
- Tank levels cannot drop below zero

Current observations and environment feedback always override this skill.