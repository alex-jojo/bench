# Predict Next Board State for Instance P11

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the 3×3 board state after clicking a specific cell (F) with glyph g1 in instance P11, using glyph-specific transition rules and the original board state for simultaneous updates.

## Possible Strategies
1. Identify the clicked cell's glyph (g1) and pre-click value (1)
2. Apply the observed transition rule for g1 when value is 1: toggle only the clicked cell (based on evidence from trajectory H13 where clicking g1=1 toggled to 0)
3. Use the original board state for simultaneous computation
4. Clip changes at boundaries and avoid chained clicks

## Retrieved Lessons
- **cell-toggle**: Provides base mechanism for value inversion (0 ↔ 1) when clicking any cell
- **state-prediction-p11-h14**: Confirms that g1=0 toggles itself and cell below, but g1=1 effects are untested
- **state-prediction-p11-h13**: Shows g1=1 toggles itself (e.g., B=1 → 0)
- **state-prediction-p11-h20**: Indicates g1=1 toggles only itself when no evidence for neighbor effects

## Execution Checklist
1. **Verify Initial State**: Confirm board is "011011111" (A=0, B=1, C=1, D=0, E=1, F=1, G=1, H=1, I=1)
2. **Identify Clicked Cell**: Button F (row 2, column 3) with value 1 and glyph g1
3. **Apply Glyph Rule for g1=1**:
   - Toggle F from 1 → 0
   - No neighbor modifications (no evidence for g1=1 affecting other cells)
4. **Use Original State for Updates**: Apply changes simultaneously using the original board state
5. **Boundary Check**: Ensure no out-of-bounds modifications
6. **Final State**: 011010111 (F toggled from 1 to 0, all others unchanged)

## Cautions
- Rules for g1=1 are based on limited evidence (trajectory H13) and may not generalize
- No neighbor modifications assumed for g1=1 due to lack of observed data
- Must use original board state for simultaneous computation
- Do not assume chained clicks or additional effects

Current observations and environment feedback always override this skill.