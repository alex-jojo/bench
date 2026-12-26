# Predict Tank Levels After Valve Opening

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after opening a specified valve based on pre-opening comparisons between its assigned tanks.

## Possible Strategies
1. **Identify Valve and Assigned Tanks**: Determine which tanks the valve connects (V1: A/B, V2: B/C, V3: C/D).  
2. **Compare Assigned Tanks**: Use the pre-opening comparison (HIGH, EQUAL, or LOW) to determine the valve's effect.  
3. **Apply Predefined Effect**: Use the comparison result to trigger the valve's predefined effect (e.g., A-1, B+1 for V1 when HIGH).  
4. **Clamp Values**: Ensure all tank levels remain non-negative after changes.  

## Retrieved Lessons
- **V1 (A/B)**:  
  - **LOW (A < B)**: A decreases by 1, B remains unchanged (confirmed in trajectory H17).  
- **V2 (B/C)**:  
  - **LOW (B < C)**: B remains unchanged, C increases by 1 (confirmed in trajectory H17).  
- **V3 (C/D)**:  
  - **LOW (C < D)**: No changes (confirmed in trajectory H11).  

## Execution Checklist
1. **Identify Valve**: Confirm the valve (V1, V2, or V3) and its assigned tanks.  
2. **Check Comparison**: Verify the pre-opening comparison (LOW, HIGH, or EQUAL) between the valve's assigned tanks.  
3. **Apply Effect**:  
   - For **V1 (A/B)** with **LOW**: A decreases by 1, B remains unchanged.  
   - For **V2 (B/C)** with **LOW**: C increases by 1, B remains unchanged.  
   - For **V3 (C/D)** with **LOW**: No changes.  
4. **Clamp Values**: If any tank level becomes negative, set it to 0.  

## Cautions
- Valve effects are strictly tied to the comparison between its assigned tanks.  
- Changes are applied simultaneously, with no interaction between valves.  
- Tank levels are clamped to zero if negative.  
- The provided rules are based on observed trajectories and may not generalize beyond the given data.  

Current observations and environment feedback always override this skill.