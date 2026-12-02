# Predict Board State After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 0 in a 3x3 grid, applying glyph-specific transition rules with value-based effects.

## Possible Strategies
1. Verify the clicked cell (B) is g1 and has value 0 using the initial board state
2. Apply g1 transition rules: toggle the clicked cell and the cell directly below (E)
3. Use the original board state for simultaneous updates
4. Clip at boundaries and preserve other cells

## Retrieved Lessons
- From state-prediction-p05-h06: g1 cells with value 0 toggle themselves and the cell below
- From state-prediction-p05-g2-toggle: Use original board state for simultaneous updates
- From state-prediction-p05-h12: Handle boundary clipping (no cell below H)

## Execution Checklist
- Confirm clicked cell B is g1 and has value 0 (initial state: B=0)
- Identify affected cells: B (self) and E (directly below)
- Apply toggle to B and E using original board state (before click)
- Leave all other cells unchanged (A, C, D, F, G, H, I)
- Verify no unintended modifications to neighboring cells

## Cautions
- Ensure all changes use the pre-click board state (100001100)
- Boundary handling: E exists (row 2, column 2) so it is toggled
- No chained interactions; all changes apply simultaneously
- Verify neighbor cell indices for 3x3 grid boundaries

Current observations and environment feedback always override this skill.