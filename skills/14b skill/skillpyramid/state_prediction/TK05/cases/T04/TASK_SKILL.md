# Valve Action State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening a specified valve, based on initial levels and pairwise comparisons between connected tanks.

## Possible Strategies
1. Identify the valve's connected tanks (V1: A-B, V2: B-C, V3: C-D)
2. Compare the initial levels of the connected tanks to determine comparison state (HIGH, EQUAL, LOW)
3. Apply pre-defined delta patterns for the valve/comparison combination
4. Clamp all resulting levels to zero if negative

## Retrieved Lessons
- **valve-action-comparison-based**: Valve-specific changes depend on comparison state (HIGH/EQUAL/LOW) between connected tanks
- **state-prediction-tk05-h06**: V1 EQUAL case may involve A-1 (observed in H06 step 4)
- **state-prediction-tk05-h02**: Level clamping rules (e.g., D=0 if negative)
- **state-prediction-tk05-h11**: V1 HIGH case involves A-1, B+1, D+1 (observed in H11 step 4)
- **state-prediction-tk05-h08**: V1 EQUAL case may involve A-1 (observed in H08 step 1)

## Execution Checklist
1. **Identify Valve Connection**:
   - V1 connects A and B
   - Current levels: A=1, B=1 → EQUAL

2. **Apply Valve-Specific Delta**:
   - Based on retrieved skills, V1 EQUAL case may involve:
     - A-1 (from state-prediction-tk05-h08)
     - No explicit changes to B, C, or D in retrieved EQUAL cases

3. **Clamp Levels to Zero**:
   - A: 1 - 1 = 0 (no clamping needed)
   - B: 1 (unchanged)
   - C: 4 (unchanged)
   - D: 7 (unchanged)

4. **Final Levels**:
   - [0, 1, 4, 7]

## Cautions
- Delta patterns for V1 EQUAL are not explicitly defined in all retrieved skills
- Some skills suggest V1 EQUAL may only affect A (e.g., state-prediction-tk05-h08)
- No evidence of changes to B, C, or D in V1 EQUAL cases
- Always verify with environment feedback if possible

Current observations and environment feedback always override this skill.