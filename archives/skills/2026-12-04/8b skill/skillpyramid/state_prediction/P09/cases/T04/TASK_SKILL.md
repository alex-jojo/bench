# Glyph-Specific Toggle Rules for P09

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific toggle rules to a clicked cell and its neighbors, respecting boundary constraints and original state.

## Possible Strategies
1. Confirm clicked cell's glyph (g1) and value (1) from observation
2. Apply g1's transition rule for value=1: toggle itself, left, and up neighbors
3. Calculate neighbor cell modifications using boundary-clipping rules
4. Generate new board state by preserving unchanged cells

## Retrieved Lessons
- Use glyph-specific toggle rules with state-based adjacency logic and boundary handling
- Apply all changes simultaneously using the original board state
- Clip at board boundaries (e.g., no left neighbor for column 1)

## Execution Checklist
- Verify clicked cell is I (row 3, column 3) with value 1
- Confirm glyph is g1 (from tile data)
- Toggle cell I (value 1 → 0)
- Toggle left neighbor H (value 1 → 0)
- Toggle up neighbor E (value 1 → 0)
- Keep all other cells unchanged (A=0, B=1, C=1, D=1, F=1, G=0)
- Output new state: 011101000

## Cautions
- No executable commands available in action_space
- Must strictly use original board state (011111011) for all calculations
- Boundary clipping must be applied to neighbor cell modifications (e.g., no right/down neighbors for cell I)
- Verify toggles match observed patterns in trajectory H01-H20
Current observations and environment feedback always override this skill.