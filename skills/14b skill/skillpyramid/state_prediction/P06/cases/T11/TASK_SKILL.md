# Predict G1 Click Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for g1 glyph cells when clicked with value 1 in 3x3 grid boards

## Possible Strategies
Apply the g1 transition rule: flip the clicked cell, its right neighbor, and its down neighbor (if they exist). Use original values for all calculations and apply changes simultaneously.

## Retrieved Lessons
- **state-prediction-p06-h03** confirms g1 rules: when clicked on 1, flip self, right, and down neighbors (clipping at boundaries)
- **state-prediction-p06-h10** clarifies right neighbor is preferred over left when available
- **state-prediction-p06-h06** emphasizes simultaneous updates using original values

## Execution Checklist
1. Parse initial state "011011110" into 3x3 grid:
   A:0 B:1 C:1
   D:0 E:1 F:1
   G:1 H:1 I:0

2. Identify clicked cell G (row 3, column 1) with value 1 and glyph g1

3. Apply g1 rule for value 1:
   - Flip self (G)
   - Flip right neighbor (H)
   - Down neighbor (row 4) is out of bounds → ignored

4. Calculate new values using neighbor_table:
   - G (1→0)
   - H (1→0)

5. Maintain all other cells unchanged

## Cautions
- Boundary clipping required for down neighbor (row 3 has no row 4)
- Always use original values for all calculations
- No chained clicks or intermediate rewards

Current observations and environment feedback always override this skill.