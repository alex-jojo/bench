# Predict Board State After g1 Click (P05)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g1 cell with value 0 in the P05 benchmark, applying glyph-specific transition rules.

## Possible Strategies
1. Verify clicked cell (B) is g1 with value 0
2. Apply g1 transition rules for value 0 (toggle self and cell below)
3. Calculate neighbor cell modifications using glyph-specific propagation
4. Generate new board state with simultaneous updates

## Retrieved Lessons
- **g1 Rule**: Clicking a g1 cell with value 0 toggles itself and the cell directly below (confirmed by B→E interaction)
- **Boundary Handling**: If cell is on bottom row, only toggle itself (not applicable here as B is row 1)
- **Simultaneous Updates**: All changes must use original board state (before click)

## Execution Checklist
1. **Verify Clicked Cell**: Confirm cell B is g1 with value 0 (original state: B=0)
2. **Apply Transition Rules**:
   - Toggle cell B (0 → 1)
   - Toggle cell E (directly below B, original state: E=1 → 0)
3. **Preserve Other Cells**: All other cells (A, C, D, F, G, H, I) remain unchanged
4. **Generate New State**: Combine changes with original state

## Cautions
- Assumes no chained interactions or delayed effects
- Requires explicit value check before transition
- Boundary handling is critical for edge cells (not applicable here)

Current observations and environment feedback always override this skill.