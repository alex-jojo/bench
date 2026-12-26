# Glyph-Specific Board State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after applying glyph-specific toggle rules to a clicked cell with value 1, following boundary constraints and simultaneous state updates.

## Possible Strategies
1. Confirm the clicked cell's glyph (g1/g2/g3) and value (0/1) from the observation
2. Apply glyph-specific toggle rules using the original board state
3. Calculate affected cells considering adjacency patterns and boundaries
4. Generate the new board state string in ABCDEFGHI order

## Retrieved Lessons
- Apply g1 toggle rules: value 1 → toggle itself, left, and up neighbors
- Use original board state for all calculations
- Clip at boundaries (e.g., no left neighbor for column 1)
- Keep all changes simultaneous and independent

## Execution Checklist
1. **Verify Click Context**: Confirm clicked cell is E (row 2, column 2) with value 1 and glyph g1
2. **Identify Affected Cells**: 
   - Target cell: E (value 1 → toggle to 0)
   - Left neighbor: D (value 0 → toggle to 1)
   - Up neighbor: B (value 0 → toggle to 1)
3. **Apply Changes Simultaneously**: 
   - Original state: 0 0 1 0 1 1 1 1 0
   - Updated values: 
     - A=0 (unchanged), B=1 (toggled), C=1 (unchanged)
     - D=1 (toggled), E=0 (toggled), F=1 (unchanged)
     - G=1 (unchanged), H=1 (unchanged), I=0 (unchanged)
4. **Generate Output**: New state string 011101110

## Cautions
- Rules depend on original board state; avoid using updated values for subsequent calculations
- No cascading effects from chained clicks
- Verify boundary handling (e.g., corner cells toggle fewer neighbors)
- This prediction assumes the clicked cell is E with value 1 and glyph g1 as specified

Current observations and environment feedback always override this skill.