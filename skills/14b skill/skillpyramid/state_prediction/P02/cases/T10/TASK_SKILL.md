# Predict Board State After Clicking Glyph g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a specific cell with a given glyph and value in a 3x3 grid, applying transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph and value from the board state.
2. Apply the glyph's transition rule based on the cell's original value.
3. Update the board state using original values and neighbor rules, clipping at boundaries.

## Retrieved Lessons
- **state-prediction-p02-h07**: For **g3**, if the clicked cell is **1**, flip **itself** and the **right neighbor** (if in bounds).
- **state-prediction-p02-h04**: Confirms that **g3** with value **1** flips **itself** and **right neighbor**.
- **state-prediction-p02-h03**: Resolves **g3** rule as flipping **itself** and **right neighbor** when value is **1**.

## Execution Checklist
1. **Map the board state**: Convert the string "110001101" to individual cell values in order A-I.
   - A=1, B=1, C=0, D=0, E=0, F=1, G=1, H=1, I=0.
2. **Identify the clicked cell**: Button G (row 3, column 1) has glyph **g3** and value **1**.
3. **Apply the g3 transition rule**:
   - If **g3** cell is **1**, flip **itself** and **right neighbor** (H).
   - Original values: G=1, H=1.
   - After flip: G=0, H=0.
4. **Update the board state**:
   - All other cells remain unchanged.
   - New board state: A=1, B=1, C=0, D=0, E=0, F=1, G=0, H=0, I=0 → "110001000".

## Cautions
- **Rule ambiguity**: Some skills (e.g., state-prediction-p02-h03) suggest **g3** only flips itself on 1, but multiple other skills (h07, h04) explicitly confirm flipping the right neighbor. Prioritize the most consistent evidence.
- **Boundary clipping**: If the right neighbor is out of bounds (e.g., column 3), it is ignored. In this case, G (column 1) has a valid right neighbor (H).
- **No chained clicks**: Only the initial click is applied; no further transitions are triggered.

Current observations and environment feedback always override this skill.