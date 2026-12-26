# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for a 3x3 grid with glyphs g1, g2, and g3 based on observed rules.

## Possible Strategies
1. Identify the clicked button's glyph and original value (0 or 1).
2. Apply the glyph-specific transition rule to the clicked cell and its neighbors using the original board state.
3. Compute the new board state by flipping cells as per the rule, ensuring simultaneous updates and boundary clipping.

## Retrieved Lessons
- **g1**: When clicked on **0**, flips the **clicked cell** and the **cell directly below** (if within bounds). (From state-prediction-p05-h07, h11, h17)
- **g2**: When clicked on **0**, flips only the **clicked cell**. (From state-prediction-p05-h07, h17)
- **g3**: When clicked on **0**, flips only the **clicked cell**. (From state-prediction-p05-h07, h17)
- **Boundary Clipping**: Neighbor updates are clipped at board boundaries (e.g., no cell below row 3). (From all retrieved skills)

## Execution Checklist
1. **Identify the clicked cell**: Button B (row 1, column 2) with value **0** and glyph **g1**.
2. **Apply g1 rule for 0**:
   - Flip **B** (original 0 → 1).
   - Flip **E** (directly below B, original 0 → 1).
3. **Use original board state**: All updates are based on the initial values (100001100).
4. **Clip at boundaries**: No neighbor below row 3 (not applicable here).
5. **No chained clicks**: Only the initial click is processed.

## Cautions
- **g1's neighbor stencil** may vary (e.g., left or below in some cases), but the most consistent rule for **0** is flipping the **cell below**.
- **g2 and g3** have no neighbor effects when clicked on **0** (confirmed in multiple trajectories).
- Ensure **simultaneous updates** using the original board to avoid chained interactions.

Current observations and environment feedback always override this skill.