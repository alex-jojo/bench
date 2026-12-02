# Valve Adjustment Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in four tanks after opening a specified valve (V1, V2, or V3) based on the comparison state between connected tanks and deterministic adjustment rules.

## Possible Strategies
1. **Verify Valve Assignment**: Confirm the tanks connected to the specified valve (V3 connects C and D).  
2. **Confirm Comparison State**: Ensure the comparison (LOW, EQUAL, HIGH) between the connected tanks matches the given input.  
3. **Apply Deterministic Adjustments**: Use the valve-specific rules for the comparison state to calculate new levels.  
4. **Clamp Values**: Ensure all tank levels are non-negative (set to zero if negative).  

## Retrieved Lessons
- **Valve V3 (C-D) LOW Adjustment**: When the comparison is LOW (C < D), C increases by 1, D remains unchanged.  
- **Clamping Rule**: If a tank's level drops below zero, set it to zero.  
- **Valve Isolation**: Only the specified valve is active; other valves have no effect.  

## Execution Checklist
- **Input Validation**:  
  - Current levels: [A, B, C, D] = [0, 0, 5, 8]  
  - Valve action: V3  
  - Comparison: LOW (C < D)  
- **Adjustment Application**:  
  - **C (5) → 5 + 1 = 6** (LOW comparison for V3)  
  - **D (8) → 8** (unchanged)  
  - **A and B remain unchanged** (not connected to V3)  
- **Final Levels**: [0, 0, 6, 8]  

## Cautions
- Ensure the comparison direction (LOW = left < right) is correctly interpreted.  
- Only apply adjustments for the specified valve; other valves are inactive.  
- Verify that no tank levels fall below zero (clamping is applied).  

Current observations and environment feedback always override this skill.