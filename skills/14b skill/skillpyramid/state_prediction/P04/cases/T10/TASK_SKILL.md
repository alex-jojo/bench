# Predict Board State After Clicking g2 Cell

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell (button F) with value 1 in Instance P04, applying glyph-specific transition rules.

## Possible Strategies
Apply the transition rule for glyph g2 when clicked on value 1, flipping the clicked cell and its right/down-left neighbors (clipping at boundaries). Use original board values for updates.

## Retrieved Lessons
- **state-prediction-p04-h08**: When a g2 cell is clicked and it is 1, it flips the clicked cell and its right and down-left neighbors (e.g., clicking B (g2, 1) flipped B, C, and D).
- **state-prediction-p04-h20**: For g2, if the clicked cell is 1, the effect is unknown (no observed instances), but h08 provides specific evidence.
- **state-prediction-p04-h05**: Rules apply simultaneously using original values, with neighbor updates depending on original clicked and neighbor values.

## Execution Checklist
1. **Identify the clicked cell**: Button F (row 2, column 3), glyph g2, value 1.
2. **Retrieve transition rule for g2 (value 1)**: Flip clicked cell and its right/down-left neighbors (clip at boundaries).
3. **Determine affected neighbors**:
   - **Right neighbor**: Column 4 (non-existent, no change).
   - **Down-left neighbor**: Row 3, column 2 (button H).
4. **Apply changes using original values**:
   - **Clicked cell F**: 1 → 0.
   - **Neighbor H**: Original value 0 → 1.
5. **Generate new board state**:
   - Original: 101011001 (A=1, B=0, C=1, D=0, E=1, F=1, G=0, H=0, I=1).
   - Updated: F=0, H=1 → New state: 101010011.

## Cautions
- Ensure updates are applied simultaneously using original values (not updated ones).
- Clip at board boundaries (e.g., no right neighbor for column 3).
- Do not assume rules for untested cases (e.g., g2 clicked on 0).

Current observations and environment feedback always override this skill.