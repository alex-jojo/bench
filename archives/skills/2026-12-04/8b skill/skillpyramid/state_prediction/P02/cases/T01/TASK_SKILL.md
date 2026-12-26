# Skill: Predict Board State After g1 Click

## Purpose
Predict the board state after clicking a cell with glyph g1 when the clicked cell's value is 1, applying glyph-specific transition rules with simultaneous state updates.

## Possible Strategies
1. Confirm the clicked cell (A) has glyph g1 and initial value 1
2. Apply base toggle to cell A (1 → 0)
3. Apply g1-specific rule: toggle cell below (D) since original value was 1
4. Maintain all other cells at their original values
5. Validate simultaneous updates using the original board state

## Retrieved Lessons
- **toggle-cell**: Invert clicked cell's value (0 ↔ 1) without affecting neighbors
- **state-prediction-p02-h18**: For g1 with value 1, toggle cell below (row+1, same column)
- **state-prediction-p02-h19**: Apply transition rules after base toggle using original board state
- **state-prediction-p02-h10**: Neighboring cells remain unchanged unless specified by glyph rules

## Execution Checklist
- Verify clicked cell A has glyph g1 and value 1
- Apply base toggle to cell A (1 → 0)
- Toggle cell D (row 2, column 1) from 0 → 1 due to g1 rule
- Keep all other cells (B, C, E, F, G, H, I) at original values
- Confirm all changes use the original board state for simultaneous updates
- Ensure no boundary violations (D is within bounds)

## Cautions
- Always use the original board state for simultaneous updates
- No cascading effects from this single click
- Boundary cells behave like interior cells for transition rules
- Verify the specific g1 rule applies only when original value was 1

Current observations and environment feedback always override this skill.