# Predict Board State After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 glyph cell with value 1, applying glyph-specific transition rules while maintaining boundary handling and neighbor-agnostic behavior.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and value (1)
2. Apply glyph-specific transition rules using the original board state
3. Calculate neighbor updates using neighbor_table_00_01_10_11
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- Use the toggle-clicked-cell skill to invert the clicked cell's value
- Apply boundary handling by ignoring non-existent neighbors
- Maintain neighbor-agnostic behavior as per rules

## Execution Checklist
- Confirm clicked cell is B (row 1, column 2) with glyph g1
- Verify initial board state: 011100110 (A=0, B=1, C=1, D=1, E=0, F=0, G=1, H=1, I=0)
- Apply transition rules for g1 with clicked=1:
  - Clicked cell (B) value toggles from 1 → 0
  - Neighbors (A, C, D, H) remain unchanged due to neighbor-agnostic behavior
- Generate new board state: 001100110

## Cautions
- Ensure all updates use the original board state
- Clip out-of-bound neighbors (none applicable here)
- Avoid chained clicks as per rules
- Verify no unintended neighbor modifications
Current observations and environment feedback always override this skill.