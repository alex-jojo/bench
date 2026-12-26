# Valve V1 Low Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels [A, B, C, D] after opening V1 with a LOW comparison between tanks A and B.

## Possible Strategies
1. Identify V1's connected tanks (A and B).  
2. Compare A and B: if A < B (LOW), apply delta changes: A-1, B+1.  
3. Clamp all tank levels to zero if negative.  
4. Leave C and D unchanged.  

## Retrieved Lessons
- **valve-driven-tank-state-prediction-framework**: LOW comparison triggers A-1, B+1.  
- **state-prediction-tk01-h11**: LOW comparison for V1 means lower tank decreases, higher increases.  
- **valve-driven-tank-state-prediction**: Delta changes apply simultaneously to connected tanks.  

## Execution Checklist
- **Step 1**: Confirm V1 is active and comparison is LOW (A < B).  
- **Step 2**: Apply delta: A = before_A - 1, B = before_B + 1.  
- **Step 3**: Clamp A and B to zero if negative.  
- **Step 4**: Output final levels [A, B, C, D].  

## Cautions
- Only apply deltas to tanks A and B.  
- Clamping is required if any tank drops below zero.  
- Use current observation overrides for comparison results.  
- No other valves are active; ignore unrelated tank interactions.  

Current observations and environment feedback always override this skill.