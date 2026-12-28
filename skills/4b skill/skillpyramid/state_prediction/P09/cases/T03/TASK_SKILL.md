# Predict G2 Click State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 0, applying glyph-specific neighbor modifications.

## Possible Strategies
1. Identify the clicked cell (F) and confirm its glyph (g2) and value (0).
2. Apply transition rules for g2 and value 0: flip the clicked cell and set the left neighbor to 1.
3. Determine affected neighbors using the stencil (left neighbor).
4. Update neighbors using neighbor_table_00_01_10_11 for (clicked=0, neighbor=1).

## Retrieved Lessons
- **cell-flip-base**: Core toggling logic for the clicked cell.
- **state-prediction-p09-h03**: Glyph-specific rules for g2 (flip cell and left neighbor).
- **state-prediction-p09-h04**: Rules for g2 when value is 0 (flip cell and set left neighbor to 1).

## Execution Checklist
1. **Identify clicked cell**: Confirm F is g2 with value 0.
2. **Apply glyph-specific rules**: 
   - Flip F from 0 → 1.
   - Set left neighbor (E) to 1 (original value 1 → remains 1).
3. **Verify neighbor modifications**: 
   - Left neighbor (E) is updated to 1.
   - No other neighbors are affected.
4. **Apply simultaneous updates**: Use original board state (011110100) to calculate new state.

## Cautions
- Ensure stencil boundaries are respected (no out-of-bounds neighbors).
- Verify neighbor_table entries for (0, neighbor) pairs.
- Avoid chained clicks; apply all changes simultaneously.

Current observations and environment feedback always override this skill.