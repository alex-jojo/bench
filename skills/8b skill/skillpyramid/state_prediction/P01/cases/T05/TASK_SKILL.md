# Predict Board State After G2 Click

## Purpose
Calculates the next board state after clicking a g2 glyph cell with a known pre-click value of 1, following glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell (G) has glyph g2 and pre-click value 1
2. Apply base toggle to the clicked cell (G)
3. Toggle the right neighbor (H) due to g2's rule for original value 1
4. Apply all changes simultaneously using the original board state

## Retrieved Lessons
- **Base Toggle**: Use toggle-clicked-cell to flip the clicked cell's value (0 ↔ 1)
- **g2 Neighbor Rule**: When g2 cell is 1, toggle the right neighbor (if exists)
- **Boundary Handling**: Clip at board boundaries - no action for edge cells

## Execution Checklist
- **Verify Clicked Cell**: Confirm G is g2 with value 1
- **Apply Base Toggle**: Change G (1 → 0)
- **Toggle Right Neighbor**: Change H (0 → 1)
- **Final State**: All other cells remain unchanged

## Cautions
- Ensure changes use the original board state (101110101)
- Clip at boundaries - H is valid neighbor for G
- No chained effects - all updates are simultaneous
- Differentiate between 0/1 clicked values for same glyph

Current observations and environment feedback always override this skill.