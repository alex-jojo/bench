# Valve-Driven Tank State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting levels of all four tanks after opening a specified valve (V1, V2, or V3) based on the comparison of its connected tanks before activation.

## Possible Strategies
1. **Identify Valve and Tanks**: Determine which tanks the valve connects (V1: A/B, V2: B/C, V3: C/D).  
2. **Compare Tanks**: Use the comparison result (HIGH, EQUAL, LOW) between the valve's connected tanks.  
3. **Apply Valve Effect**:  
   - **HIGH**: Increase the higher tank by +1, leave the lower tank unchanged.  
   - **EQUAL**: Increase the second tank by +1, leave the first tank unchanged.  
   - **LOW**: Decrease the lower tank by -1, increase the higher tank by +1.  
4. **Clamp Values**: Set any tank level below zero to zero.  
5. **Output Result**: Return the updated [A, B, C, D] levels.

## Retrieved Lessons
- **Valve Effects**:  
  - For **V2 (B/C)** with **EQUAL** comparison, the second tank (C) increases by +1 (confirmed in trajectory H06 and H02).  
  - All valve effects are determined solely by the comparison between its connected tanks.  
- **Clamping**: Negative values are clamped to zero.  
- **Unresolved Cases**: HIGH comparisons for valves are untested but follow the same logic as EQUAL/LOW.

## Execution Checklist
1. **Identify Valve**: Confirm the valve is V2 (connected to B and C).  
2. **Compare Tanks**: Check if B and C are equal (HIGH, EQUAL, or LOW).  
3. **Apply Effect**:  
   - For **EQUAL** (B=4, C=4): Increase C by +1.  
4. **Update Levels**:  
   - A: 7 (unchanged)  
   - B: 4 (unchanged)  
   - C: 4 + 1 = 5  
   - D: 6 (unchanged)  
5. **Validate**: Ensure no tank level is negative.  

## Cautions
- **Comparison Accuracy**: Ensure the comparison is between the correct tanks (e.g., B and C for V2).  
- **Single Activation**: The valve only opens once, so no repeated effects.  
- **Unverified Rules**: HIGH comparisons for valves are untested and may vary.  
- **Clamping**: Always check for negative values after applying effects.  

Current observations and environment feedback always override this skill.