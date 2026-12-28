# Predict Glyph Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g2 on cell F (row 2, column 3) with the initial state "100111011".

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1).
2. Apply glyph g2's transition rules for a clicked value of 1.
3. Update the clicked cell and its neighbors according to the rules.

## Retrieved Lessons
- Glyph g2's transition rules: When clicked value is 1, the cell flips to 0 and neighbors are updated based on their original values.
- Neighbor interactions follow stencil-defined rules (up and down for cell F).

## Execution Checklist
1. Confirm clicked cell is F (row 2, column 3) with glyph g2.
2. Check initial value of F is 1.
3. Apply cell flip: F becomes 0.
4. Update neighbors (C, I) based on glyph g2 rules:
   - C (original 0) → 1
   - I (original 1) → 0
   - E (original 1) remains unchanged.

## Cautions
- Ensure neighbor interactions follow the stencil-defined rules.
- Clip at board boundaries.
- Do not trigger chained clicks.
- Current observations and environment feedback always override this skill.