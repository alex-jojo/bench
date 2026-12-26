# Valve Impact Prediction for V2 (EQUAL Case)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the four-tank water levels after opening valve V2 when tanks B and C are EQUAL

## Possible Strategies
1. Identify valve V2's connected tanks (B and C)
2. Confirm the comparison state is EQUAL (B = C)
3. Apply the rule: increase tank A by 1, leave other tanks unchanged

## Retrieved Lessons
- From state-prediction-tk06-h04: "When opening V2, if B = C (EQUAL), increase A by 1"
- From state-prediction-tk06-h08: "V2 EQUAL (B = C): A increases by 1, others unchanged"
- From valve-driven-state-prediction-pattern: "Changes apply simultaneously to all tanks, not just connected ones"

## Execution Checklist
1. Verify initial levels [A, B, C, D] = [5, 5, 5, 8]
2. Confirm comparison state: B (5) = C (5) → EQUAL
3. Apply V2 EQUAL rule: 
   - A = 5 + 1 = 6
   - B = 5 (unchanged)
   - C = 5 (unchanged)
   - D = 8 (unchanged)
4. Clamp results: All values ≥ 0 (no clamping needed)

## Cautions
- This rule only applies when B and C are EQUAL
- No changes occur to tanks B, C, or D in this specific case
- Other valve cases (V1, V3) or different comparison states require different rules

Current observations and environment feedback always override this skill.