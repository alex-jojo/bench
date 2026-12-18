# Predict Board State with Glyph Rules

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a cell with glyph-based transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2 for button A)
2. Determine transition rules for g2 based on clicked value (0)
3. Apply flip to clicked cell (A)
4. Calculate neighbor interactions using original values and clicked value
5. Construct new board state with simultaneous updates

## Retrieved Lessons
- **cell-flipping-with-glyph-value-neighbor-interaction**: Value-dependent flip and neighbor interaction logic for g1/g2/g3 glyphs
- **state-prediction-p06-h17**: Specific application of glyph rules to P06 instance with boundary handling

## Execution Checklist
1. **Verify Glyph**: Confirm button A has glyph g2 (from layout: A=g2)
2. **Check Value**: Confirm clicked cell value is 0 (from input: "clicked cell value: 0")
3. **Apply Rules**: 
   - For g2 with value 0: Flip cell only (no neighbor interactions)
4. **Boundary Handling**: 
   - Cell A (row 1, column 1) has right neighbor B and down neighbor D
   - But g2 value 0 rule specifies no neighbor interactions
5. **Construct New State**:
   - Original board: 001101110 (A=0, B=0, C=1, D=1, E=0, F=1, G=1, H=1, I=0)
   - Flip A (0→1): New state = 101101110

## Cautions
- Same glyph may have different effects based on clicked value
- Neighbor interactions depend on both clicked and neighbor original values
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.