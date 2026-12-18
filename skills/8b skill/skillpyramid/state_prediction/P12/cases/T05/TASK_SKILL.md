# Unified Glyph Transition Rules for g1, g2, g3

## Purpose
Define cell state transitions for glyphs g1, g2, g3 based on clicked cell value (0/1) and neighbor relationships. Applies to 3x3 boards with boundary clipping.

## Possible Strategies
1. **Identify Glyph**: Confirm clicked cell I has glyph g1
2. **Check Value**: Verify clicked cell value is 1
3. **Apply g1 Rule**: 
   - For value 1: Flip itself and right neighbor (if exists)
4. **Boundary Handling**: 
   - Cell I (column 3) has no right neighbor
5. **Simultaneous Updates**: 
   - Only flip cell I (from 1→0)
6. **Construct New State**: 
   - Keep all cells unchanged except I

## Retrieved Lessons
- From board-transition-rules-g1g2g3: g1 with value 1 flips itself and right neighbor
- Boundary cells ignore non-existent neighbors
- Updates are applied simultaneously using original values

## Execution Checklist
- Confirm clicked cell is I (row 3, column 3)
- Verify original value is 1
- Apply g1 rule for value 1: flip cell I
- Leave all other cells unchanged
- Construct new state: 110111010

## Cautions
- Ensure no chained updates are triggered
- Verify boundary conditions for right neighbor
- Use original values for all calculations
- No changes to cells outside defined stencil

Current observations and environment feedback always override this skill.