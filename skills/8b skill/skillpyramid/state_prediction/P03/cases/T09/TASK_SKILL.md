# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific transition rules to a clicked cell with known value and position.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the original board state
2. Retrieve glyph-specific transition rules from the rule table
3. Determine affected neighbors using stencil patterns based on glyph type
4. Apply neighbor_table_00_01_10_11 logic using original board values
5. Compute new board state with simultaneous updates using original board state

## Retrieved Lessons
- **Glyph-specific behavior**: g2 cells toggle their own value without neighbor interactions (confirmed by multiple skill implementations)
- **Boundary handling**: Clip at board boundaries when accessing neighbors
- **Simultaneous updates**: All changes must be calculated using the original board state before any modifications

## Execution Checklist
1. **Identify Clicked Cell**: 
   - Button: F
   - Position: Row 2, Column 3
   - Glyph: g2
   - Original Value: 0

2. **Apply Glyph Rule**:
   - For **g2** cells: Toggle the clicked cell's value (0 ↔ 1)
   - No neighbor interactions required for g2 (confirmed by multiple skill implementations)

3. **Calculate New State**:
   - Original board: 0 1 0 | 0 1 0 | 1 0 1
   - Clicked cell (F) changes from 0 → 1
   - Final board: 0 1 0 | 0 1 1 | 1 0 1

4. **Verify Constraints**:
   - Only affected cell: F
   - No neighbor modifications
   - Simultaneous update applied

## Cautions
- Assumes no neighbor interactions for g2 cells (confirmed by multiple skill implementations)
- Requires accurate mapping of board positions to indices
- Always use original board state for calculations
- Boundary clipping is automatically handled for edge cells

Current observations and environment feedback always override this skill.