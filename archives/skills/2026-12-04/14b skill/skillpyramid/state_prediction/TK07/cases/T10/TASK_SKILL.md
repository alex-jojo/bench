# Valve Action Prediction for TK07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the resulting water levels in tanks A-D after opening a specific valve (V1, V2, or V3), based on the comparison state (HIGH/EQUAL/LOW) between assigned tanks.

## Possible Strategies
Use valve-specific rules for tank adjustments based on comparison state (HIGH/EQUAL/LOW) between assigned tanks. Apply changes to affected tanks while preserving others. Clamp resulting levels to non-negative values.

## Retrieved Lessons
- **state-prediction-tk07-h07**: For V1 (A-B) LOW (A < B), decrease B by 1. This is supported by trajectory evidence where B was reduced when A < B.
- **state-prediction-tk07-h08**: Confirms V1 LOW triggers B decrease by 1.
- **valve-comparison-state-evaluator**: Ensures correct identification of comparison state between assigned tanks.

## Execution Checklist
1. **Evaluate Comparison State**  
   - For V1 (A-B): Confirm A < B (LOW) using the comparison evaluator.  
   - If comparison state is LOW, apply the rule: Decrease B by 1.  
   - No changes to other tanks (A, C, D) unless explicitly defined.  

2. **Apply Changes**  
   - Initial levels: [A=2, B=4, C=3, D=6]  
   - B = 4 - 1 = 3  

3. **Clamp Negative Values**  
   - All resulting levels are non-negative.  

4. **Return Updated Levels**  
   - Final levels: [2, 3, 3, 6]  

## Cautions
- Rules vary between valves; ensure only the specified valve (V1) is applied.  
- Negative levels must be clamped to zero.  
- Comparison state must match exact tank pairs for each valve (V1: A-B).  

Current observations and environment feedback always override this skill.