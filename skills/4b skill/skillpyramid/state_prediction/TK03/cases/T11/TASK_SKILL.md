# Valve-Driven Level Prediction Based on Tank Comparisons

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels after opening a valve (V3) based on comparison between its assigned tanks (C and D) and predefined rules.

## Possible Strategies
1. Identify the valve (V3) and its assigned tanks (C and D).
2. Compare the current levels of C and D. For EQUAL, apply the rule: C decreases by -1, D remains unchanged.
3. Apply changes to all affected tanks simultaneously.
4. Clamp values to non-negative integers.

## Retrieved Lessons
- **V3 (EQUAL):** C decreases by -1, D remains unchanged (confirmed in state-prediction-tk03-h08 and state-prediction-tk03-h13).
- **Clamping:** Ensure no tank level drops below zero.

## Execution Checklist
1. **Identify Valve:** Confirm the active valve is V3 (C and D).
2. **Compare Tanks:** Check if C and D are equal (7 == 7 → EQUAL).
3. **Apply Rule:** 
   - C: 7 → 7 - 1 = 6
   - D: 7 → remains 7
4. **Update Levels:** 
   - A and B remain unchanged: [1, 9]
   - C and D: [6, 7]
5. **Validate:** Ensure all values are non-negative ([1, 9, 6, 7]).

## Cautions
- Rules are based on observed patterns (EQUAL for V3) but may conflict with unverified cases (e.g., V3 HIGH).
- Always prioritize environment feedback over pre-defined rules.
- If comparison differs (HIGH/LOW), apply corresponding rules from retrieved skills.