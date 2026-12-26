# Predict Next State for Instance P03

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 grid with glyphs g1, g2, g3 based on observed rules

## Possible Strategies
1. Identify clicked cell's glyph and pre-click value
2. Apply glyph-specific transition rules (g1: flip self/right/down when 1; g2: flip self always; g3: flip self when 0)
3. Calculate new state using original board values and clipping boundaries

## Retrieved Lessons
- **g1 rules**: When clicked on 1, flips self, right, and down neighbors (state-prediction-p03-h04)
- **g2 rules**: Always flips self only (state-prediction-p03-h03)
- **g3 rules**: Flips self when 0, but behavior for 1 is uncertain (state-prediction-p03-h08)

## Execution Checklist
1. **Map initial state**: Convert "110011000" to 3x3 grid:
   ```
   A B C
   D E F
   G H I
   ```
   Values: A=1, B=1, C=0, D=0, E=1, F=1, G=0, H=0, I=0

2. **Identify clicked cell**: Button B (row 1, column 2) with value 1 and glyph g1

3. **Apply g1 rule for value 1**:
   - Flip B (1→0)
   - Flip right neighbor C (0→1)
   - Flip down neighbor E (1→0)
   - No other neighbors affected (boundary clipping applies)

4. **Construct new state**:
   - A=1, B=0, C=1
   - D=0, E=0, F=1
   - G=0, H=0, I=0
   - Final state: "101001000"

## Cautions
- g1's effect on 1 is confirmed by multiple trajectories (h04, h08)
- g3's behavior for 1 is uncertain (no conclusive evidence)
- All changes must use original board values simultaneously
- No chained clicks or neighbor effects beyond specified rules

Current observations and environment feedback always override this skill.