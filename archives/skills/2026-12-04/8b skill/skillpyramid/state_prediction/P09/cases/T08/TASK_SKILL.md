# Glyph-Specific Toggle Rules for g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 glyph on a 3x3 grid when the clicked cell has value 1.

## Possible Strategies
1. Verify the clicked cell (H) is g3 glyph and has value 1
2. Apply g3 transition rules for cell value 1: toggle itself and right neighbor (I)
3. Calculate new board state with simultaneous updates using original values

## Retrieved Lessons
- Use glyph-specific toggle rules with state-based adjacency logic and boundary handling
- Apply changes simultaneously using original board state
- Clip at board boundaries (no right neighbor for column 3)

## Execution Checklist
- Confirm clicked cell H has glyph g3 and value 1
- Toggle cell H (value 1 → 0) and right neighbor I (value 1 → 0)
- Keep all other cells unchanged (A=1, B=0, C=0, D=0, E=1, F=1, G=1)
- Output new state: 100011100

## Cautions
- Ensure no cascading effects from chained clicks
- Verify boundary handling for edge cells (H has no right neighbor beyond I)
- Use original board state for all calculations

Current observations and environment feedback always override this skill.