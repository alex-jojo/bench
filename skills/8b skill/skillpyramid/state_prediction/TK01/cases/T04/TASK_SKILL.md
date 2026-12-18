# Valve Level Prediction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve, based on comparison cases between connected tanks and fixed delta vectors.

## Possible Strategies
1. Identify the specified valve (V1, V2, or V3)
2. Compare the levels of tanks connected to the valve to determine the comparison case (HIGH, EQUAL, LOW)
3. Retrieve the delta vector for the valve and comparison case from the rule table
4. Apply the delta vector to all four tanks simultaneously with clamping to zero
5. Return the updated tank levels

## Retrieved Lessons
- **Valve Delta Rules (state-prediction-tk01-h17):** V1's HIGH case uses delta vector `[+1, 0, +1, 0]` (A and C increase by 1)
- **Delta Application (valve-delta-rule-application):** All four tanks are updated simultaneously using `next_state[i] = max(0, before[i] + delta[i])`
- **Comparison Logic (state-prediction-tk01-h02):** HIGH means left tank (A for V1) exceeds right tank (B for V1)

## Execution Checklist
1. **Identify Valve:** Confirm action is V1
2. **Determine Comparison Case:** 
   - Compare A (10) and B (6) → A > B → HIGH
3. **Retrieve Delta Vector:** 
   - V1 HIGH case → `[+1, 0, +1, 0]`
4. **Apply Delta Vector:**
   - A: 10 + 1 = 11
   - B: 6 + 0 = 6
   - C: 4 + 1 = 5
   - D: 8 + 0 = 8
5. **Clamp Values:** All values are non-negative, no changes needed

## Cautions
- Ensure correct comparison case determination (HIGH for A > B)
- Verify delta vector matches the specified valve and comparison case
- Apply all four tank updates simultaneously
- Clamp values to zero if any calculation results in negative numbers

Current observations and environment feedback always override this skill.