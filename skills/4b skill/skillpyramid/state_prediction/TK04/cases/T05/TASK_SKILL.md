# Valve Effect Prediction Based on Comparison

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in all four tanks after a single valve opens, based on comparisons between its assigned tanks.

## Possible Strategies
1. **Identify Valve Assignment**: V1 controls tanks A and B, V2 controls B and C, V3 controls C and D.  
2. **Determine Comparison**: Use the given comparison (HIGH, EQUAL, or LOW) between the valve's assigned tanks.  
3. **Apply Predefined Effects**:  
   - For **V1 (A/B)** with **HIGH** (A > B): A increases by 1, B remains unchanged, C increases by 1.  
   - For **V2 (B/C)** with **HIGH** (B > C): B decreases by 1, C increases by 1.  
   - For **V3 (C/D)** with **HIGH** (C > D): D increases by 1, C remains unchanged.  
4. **Simultaneously Apply Changes**: Adjust all affected tanks by the determined values.  
5. **Clamp to Zero**: If any tank level drops below zero, set it to zero.  

## Retrieved Lessons
- **valve-effect-determination-based-on-tank-comparison**: Uses comparison results to determine valve effects.  
- **Effect Rules**: V1's HIGH effect increases A and C by 1, while keeping B unchanged.  

## Execution Checklist
1. **Verify Valve and Comparison**: Confirm the valve (V1) and comparison (HIGH) from the input.  
2. **Assign Tanks**: V1 controls A and B.  
3. **Check Comparison**: A (9) > B (4) → HIGH.  
4. **Apply Changes**:  
   - A: 9 + 1 = 10  
   - B: 4 (unchanged)  
   - C: 0 + 1 = 1  
   - D: 9 (unchanged)  
5. **Validate Non-Negativity**: All values are ≥ 0.  

## Cautions
- Effects are strictly based on the comparison between the valve's assigned tanks, not other tanks.  
- Only the valve's assigned tanks are modified; other valves are inactive.  
- Conflicting or untested cases (e.g., V2's LOW effect on D) are not addressed here.  

Current observations and environment feedback always override this skill.