# P12 Glyph Transition Predictor

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click operation on P12 instance, applying glyph-specific transition rules with atomic cell-flip reuse.

## Possible Strategies
1. Identify the clicked cell's glyph and pre-click value
2. Apply universal cell-flip operation to the clicked cell
3. Apply glyph-specific neighbor transformations using original board state
4. Clip changes at board boundaries
5. Combine all updates into final board configuration

## Retrieved Lessons
- **cell-value-flip**: Provides atomic cell toggle operation as foundation for all transitions
- **state-prediction-p12-h09**: Implements glyph-specific transition rules with cell-flip reuse
- **state-prediction-p12-h06**: Applies atomic cell-flip for neighbor transformation with boundary clipping

## Execution Checklist
1. **Identify clicked cell** (B in this case) and its **glyph** (g1)
2. **Check pre-click value** (0 as given in the task)
3. **Apply cell-value-flip** to clicked cell (B: 0 → 1)
4. **Apply glyph-specific rules** for g1:
   - When clicked cell was **0**, **only the clicked cell flips** (per state-prediction-p12-h09)
   - **No neighbor changes** required for this case
5. **Clip changes** at board boundaries (no out-of-bounds operations)
6. **Update all cells simultaneously** using original board state (100110100)

## Cautions
- Conflicting rule definitions between retrieved skills (e.g., h06 vs h09 for g1 on 0)
- Unresolved cases for g2 and g3 when clicked on 1 or 0
- Requires explicit glyph-specific rule tables for neighbor transformations
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.