# Predict G2 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 1, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1).
2. Apply the g2 transition rules: flip the clicked cell and modify affected neighbors based on the original board state.
3. Use the neighbor_table_00_01_10_11 to determine neighbor updates for (clicked, neighbor) pairs.

## Retrieved Lessons
- **cell-value-flip**: Flip the clicked cell's value (0 ↔ 1) independently of neighbors.
- **state-prediction-p03-h20**: Apply glyph-specific neighbor rules for g2: flip up/down neighbors when clicked is 0, set up/down neighbors to 0/1 when clicked is 1.

## Execution Checklist
1. **Confirm clicked cell**: Verify the clicked cell is g2 (button C) with value 1.
2. **Flip clicked cell**: Use `cell-value-flip` to toggle the clicked cell from 1 → 0.
3. **Apply neighbor rules for g2**:
   - **Down neighbor (E)**: Original value is 0. Since clicked is 1, set E to 1 (based on g2 rules).
   - **Up and right neighbors**: None (boundary conditions apply).
   - **Left neighbor (B)**: Not affected by g2 rules.
4. **Simultaneous updates**: Apply all changes using the original board state before the click.

## Cautions
- Ensure neighbor stencil definitions match board boundaries (e.g., no out-of-bounds neighbors).
- Verify neighbor_table_00_01_10_11 applies to the clicked value (1) and neighbor values.
- Do not trigger chained clicks; apply all changes simultaneously.
- The final board state must match the terminal reward criteria (exact match for the goal).

Current observations and environment feedback always override this skill.