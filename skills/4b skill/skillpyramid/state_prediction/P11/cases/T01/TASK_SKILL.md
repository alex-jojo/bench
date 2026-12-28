# Predict Glyph g3 Effect

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph cell, applying transition rules to the clicked cell and its neighbors.

## Possible Strategies
1. Identify the clicked cell's glyph (g3) and its original value (1).
2. Apply the transition rules for g3: flip the clicked cell's value (1 → 0) and check neighbor effects.
3. Use the original board state to determine neighbor updates based on the stencil.

## Retrieved Lessons
- **base-cell-flip**: Flips the clicked cell's value (0 ↔ 1) without affecting neighbors.
- **state-prediction-p11-h16**: For g3, delegates to base-cell-flip for universal flip, with no neighbor changes.

## Execution Checklist
1. **Confirm clicked cell**: Button I (row 3, column 3) has glyph g3 and original value 1.
2. **Apply glyph-specific rule**: g3 flips the clicked cell (1 → 0).
3. **Check neighbors**: Button I has no neighbors (edge cell), so no changes.
4. **Update board**: Replace cell I's value from 1 to 0.

## Cautions
- Requires exact neighbor_table entries for glyph-specific effects; assumes rules apply independently of goal.
- No chained clicks or additional neighbor modifications for g3.
- Boundary cells (like I) have no neighbors and are unaffected.

Current observations and environment feedback always override this skill.