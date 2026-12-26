# Predict Next State for P06 (g2 Click on 0)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for instance P06 when clicking a g2 cell with value 0

## Possible Strategies
Apply glyph-specific transition rules using original board values, flipping the clicked cell and its up neighbor as per observed behavior in trajectory H03.

## Retrieved Lessons
- From state-prediction-p06-h03: When clicking a g2 cell with value 0, flip the clicked cell and its up neighbor (confirmed by Step 4: H=0 → 1 and E=0 → 1)
- From state-prediction-p06-h10: Confirmed that g2 with value 0 only affects the clicked cell (but this contradicts h03 evidence)
- From state-prediction-p06-h06: Emphasizes using original values and clipping at boundaries

## Execution Checklist
1. Confirm clicked cell is H (row 3, column 2) with value 0
2. Identify up neighbor (E at row 2, column 2)
3. Flip clicked cell (H) from 0 → 1
4. Flip up neighbor (E) from 0 → 1
5. Leave all other cells unchanged (A=1, B=0, C=0, D=0, F=0, G=1, I=0)
6. Apply changes simultaneously using original values
7. Clip at boundaries (no out-of-bound neighbors to flip)

## Cautions
- Conflicting rules between h03 and h10 for g2 on 0 - prioritize h03 as it has direct evidence
- Ensure changes are applied simultaneously, not sequentially
- Verify that no other neighbors are affected beyond the up neighbor
- Boundary clipping is already handled as H has a valid up neighbor (E)

Current observations and environment feedback always override this skill.