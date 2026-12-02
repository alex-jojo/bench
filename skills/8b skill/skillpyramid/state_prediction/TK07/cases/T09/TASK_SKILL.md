# Valve Effect Prediction Based on Comparison

## Purpose
Predicts the new water levels in tanks A, B, C, and D after opening a specified valve (V1, V2, or V3) based on the comparison state between its connected tanks. Applies simultaneous adjustments and enforces zero-clamping for all tanks.

## Possible Strategies
1. **Identify Valve Connections**: V1 connects tanks A and B.  
2. **Apply Comparison Rules**: For EQUAL comparison between A and B, increase A and B by 1, decrease C and D by 1.  
3. **Simultaneous Adjustments**: Modify all four tanks at once.  
4. **Zero-Clamping**: Ensure no tank level falls below zero.  

## Retrieved Lessons
- **Valve Adjustment Logic**: From `valve-adjustment-based-on-comparison`, EQUAL comparison for V1 triggers:  
  - A +1, B +1, C -1, D -1.  
- **Validation**: Confirms simultaneous changes and zero-clamping constraints.  
- **Unresolved Cases**: Ignores untested EQUAL scenarios for other valves.  

## Execution Checklist
- **Input Verification**: Confirm initial levels [3, 3, 4, 9] and comparison EQUAL for V1.  
- **Apply Adjustments**:  
  - A = 3 + 1 = 4  
  - B = 3 + 1 = 4  
  - C = 4 - 1 = 3  
  - D = 9 - 1 = 8  
- **Clamp Values**: All values are non-negative.  
- **Output Result**: Final levels [4, 4, 3, 8].  

## Cautions
- **No Overriding Rules**: Only V1’s adjustments apply; V2/V3 remain inactive.  
- **Zero-Clamping**: Mandatory for all tanks (e.g., if C had been 0, it would stay 0).  
- **Comparison Accuracy**: Ensure the initial comparison (EQUAL) matches the valve’s connected tanks (A vs B).  

Current observations and environment feedback always override this skill.