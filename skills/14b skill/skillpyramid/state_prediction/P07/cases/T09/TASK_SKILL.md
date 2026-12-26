# Predict G3 Click Effect for Instance P07

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph with a known pre-click value (0 or 1) using glyph-specific transition rules.

## Possible Strategies
Apply the glyph-specific transition rules for g3, using the pre-click value to determine neighbor updates via the neighbor_table. For g3, when clicked on 0, flip the clicked cell and its left neighbor (if within bounds). When clicked on 1, flip the clicked cell and its cell above (if within bounds).

## Retrieved Lessons
- **state-prediction-p07-h08** provides explicit rules for g3: when clicked on 0, flip self and left neighbor; when clicked on 1, flip self and cell above.
- **state-prediction-p07-h12** and **state-prediction-p07-h17** note inconsistencies in g3 rules when clicked on 0, but the most consistent rule across evidence is flipping self and left neighbor for g3 on 0.

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) with glyph g3.
2. **Check pre-click value**: The clicked cell value is 0 (from initial observation).
3. **Apply g3 transition rule for value 0**:
   - Flip the clicked cell (B) from 0 → 1.
   - Flip the left neighbor (A) from 0 → 1 (since A exists in column 1, row 1).
4. **Leave other cells unchanged** (no other neighbors are affected per the rule).
5. **Generate final board state** using original values for all calculations.

## Cautions
- Conflicting evidence exists for g3 when clicked on 0 (some rules suggest left/down neighbors, others only left). This skill uses the most consistent rule from **state-prediction-p07-h08**.
- Ensure no chained clicks are triggered (only the initial click is applied).
- Always use the original board state for simultaneous updates.

Current observations and environment feedback always override this skill.