# Predict Board After g1 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking glyph g1 on cell F (row 2, column 3) with original value 0, applying glyph-specific neighbor rules.

## Possible Strategies
1. Identify cell F's glyph (g1) and value (0).  
2. Determine affected neighbors based on the glyph's stencil (up, down, left).  
3. Apply neighbor_table for (clicked=0, neighbor=0/1) to update neighbors.  
4. Flip clicked cell value (0 → 1).  
5. Apply changes simultaneously using original board state.

## Retrieved Lessons
- **state-prediction-p11-h02**: Use glyph-specific rules for g1, g2, g3.  
- **base-cell-flip**: Flip clicked cell value (0 → 1).  
- **neighbor_table_00_01_10_11**: For (clicked=0, neighbor=0 → 1, neighbor=1 → 0).

## Execution Checklist
1. Confirm cell F's glyph is g1 and value is 0.  
2. Identify neighbors: C (1,3), E (2,2), I (3,3).  
3. Apply neighbor_table:  
   - C (1): 0 → 1 → 0  
   - E (1): 0 → 1 → 0  
   - I (1): 0 → 1 → 0  
4. Flip F's value: 0 → 1.  
5. Update board state:  
   - A B C D E F G H I → 1 0 0 1 0 1 0 0 0.

## Cautions
- Ensure stencil boundaries are respected (no out-of-bounds neighbors).  
- Verify neighbor_table applies to clicked value 0.  
- Avoid chained clicks; apply all changes simultaneously.  
- Current observations override this skill.