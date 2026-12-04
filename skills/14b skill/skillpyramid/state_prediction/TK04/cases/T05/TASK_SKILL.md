# Valve Effect Prediction for Tank Levels

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels of four tanks (A, B, C, D) after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/LOW/EQUAL) of the connected tanks.

## Possible Strategies
1. Identify the valve's connected tank pair:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
2. Determine the comparison state (HIGH/LOW/EQUAL) between the connected tanks using the given water levels.
3. Apply the valve-specific level changes based on the comparison state and trajectory-specific rules.
4. Clamp any negative tank levels to 0.

## Retrieved Lessons
- **tank-comparison-based-valve-effect**: Provides comparison logic for determining HIGH/LOW/EQUAL states between connected tanks.
- **state-prediction-tk04-h01**: For V1 (A-B) HIGH, applies A-1, B+1, while other tanks remain unchanged.
- **state-prediction-tk04-h18**: For V1 (A-B) HIGH, applies A+1, C-1, D+1 (but this may conflict with other rules).
- **state-prediction-tk04-h12**: For V1 (A-B) EQUAL, applies A-1, C+1, others unchanged.

## Execution Checklist
1. **Identify Valve Connection**:
   - V1 connects A and B.
2. **Compare Levels**:
   - Given levels [9, 4, 0, 9], A (9) > B (4) → Comparison state: **HIGH**.
3. **Apply V1 Rule for HIGH**:
   - Based on **state-prediction-tk04-h01**, apply A-1, B+1.
   - Resulting levels: A = 9-1 = 8, B = 4+1 = 5, C = 0, D = 9.
4. **Clamp Negative Levels**:
   - No negative values in this case.
5. **Final Levels**:
   - [8, 5, 0, 9].

## Cautions
- Valve-specific rules (e.g., V1 HIGH) may vary across trajectories. Use the most relevant rule from retrieved skills.
- Conflicting rules (e.g., different changes for V1 HIGH in different skills) require prioritization based on trajectory evidence.
- Always clamp negative tank levels to 0 after applying changes.
- This skill assumes only the specified valve is active; other valves remain closed.

Current observations and environment feedback always override this skill.