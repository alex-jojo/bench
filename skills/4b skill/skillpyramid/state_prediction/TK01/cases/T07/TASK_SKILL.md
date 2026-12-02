# Valve V1 Equal Comparison Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict tank levels [A, B, C, D] after opening V1 with an EQUAL comparison between its connected tanks (A and B).

## Possible Strategies
1. Identify V1's connected tanks (A and B).  
2. Compare A and B: if EQUAL, apply V1's predefined effect (increase B by +1).  
3. Apply changes to all tanks simultaneously.  
4. Clamp all tank levels to zero if they drop below zero.  

## Retrieved Lessons
- **valve-driven-tank-state-prediction-framework**: EQUAL comparisons trigger B increase for V1.  
- **state-prediction-tk01-h11**: V1 increases B by 1 when A == B.  
- **valve-driven-tank-state-prediction**: Valve effects are determined solely by connected-tank comparisons.  

## Execution Checklist
1. Confirm active valve is V1.  
2. Verify comparison between A and B is EQUAL.  
3. Apply +1 to B (no change to A).  
4. Clamp all tank levels to zero if negative.  
5. Output final [A, B, C, D] levels.  

## Cautions
- Only applies to V1 with EQUAL comparisons.  
- Tank levels are clamped to zero if negative.  
- Framework assumes default logic for EQUAL comparisons; no commands are executed.  
- If comparison results differ from expected, re-evaluate tank states before applying valve effects.  

Current observations and environment feedback always override this skill.