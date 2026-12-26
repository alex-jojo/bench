# Predict Board State for Instance P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific button in a 3x3 grid with glyph-based transition rules for state prediction tasks.

## Possible Strategies
Apply glyph-specific transition rules using original board values, considering clicked cell value and neighbor tables. For g3, only the clicked cell is flipped.

## Retrieved Lessons
- **state-prediction-p06-h03** provides explicit rules for g3: "Always flip the clicked cell, regardless of its original value (0 or 1). No neighbors are affected."
- **state-prediction-p06-h10** confirms g3 behavior: "Clicking a g3 button flips the clicked cell (0→1 or 1→0). No neighbors are affected."

## Execution Checklist
1. Identify the clicked button (B) and its glyph (g3)
2. Check the clicked cell's original value (0)
3. Apply the g3 rule: Flip the clicked cell only
4. Maintain all other cells unchanged
5. Construct the new board state using original values except for the flipped cell

## Cautions
- Only the clicked cell is affected for g3; no neighbor changes
- Always use original board values for calculations
- Boundary clipping is not needed for g3 as no neighbors are affected
- No chained clicks or simultaneous updates required for this glyph

Current observations and environment feedback always override this skill.