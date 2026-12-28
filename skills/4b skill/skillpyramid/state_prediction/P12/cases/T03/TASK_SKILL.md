# Predict G1 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph on a 3x3 grid, applying glyph-specific rules for cell flipping and neighbor transitions.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and original value (0).
2. Apply the core cell flip operation to toggle the clicked cell's value.
3. Apply glyph-specific neighbor rules for g1: flip right and down neighbors based on their original values.

## Retrieved Lessons
- **cell-flip-base**: Handles the core cell flip operation (0 ↔ 1).
- **state-prediction-p12-h08**: Defines neighbor rules for g1: when clicked cell is 0, right and down neighbors are toggled based on their original values.
- **state-prediction-p12-h01**: Specifies that g1 affects right and down neighbors.

## Execution Checklist
1. **Locate button B**: Confirm it is at row 1, column 2 with glyph g1.
2. **Check clicked cell value**: Confirm B is 0.
3. **Apply cell flip**: Toggle B from 0 → 1.
4. **Apply neighbor rules for g1**:
   - **Right neighbor (C)**: Original value 0 → remains 0.
   - **Down neighbor (E)**: Original value 1 → toggled to 0.
5. **Simultaneously update all cells**: Apply changes using the original board state, ignoring boundaries.

## Cautions
- Ensure neighbor rules are applied correctly based on the stencil (right and down neighbors for g1).
- Verify the initial state is correctly interpreted as A-I order (100110100).
- Boundary conditions (e.g., no right/down neighbors) are ignored.
- The final board state is computed using the original values before any changes.

Current observations and environment feedback always override this skill.