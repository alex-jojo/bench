# Predict Board State After Clicking g3

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g3 cell (button A) with value 1 on a 3x3 grid following glyph-specific transition rules.

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and neighbors using original board values. For g3, flipping the self and right neighbor when the clicked cell is 1.

## Retrieved Lessons
- **state-prediction-p08-h12** provides explicit rules for g3: flipping self and right neighbor when clicked cell is 1.
- **state-prediction-p08-h04** and **state-prediction-p08-h14** confirm self-flip rules for all glyphs but do not address neighbor effects for g3.
- **state-prediction-p08-h11** notes uncertainty about neighbor effects but provides context for value-based rules.

## Execution Checklist
1. **Identify clicked cell**: Button A (row 1, column 1) with glyph g3 and value 1.
2. **Apply g3 rule for value 1**: Flip self (A) and right neighbor (B).
   - Original board: `110111000` (A=1, B=1).
   - After flip: A=0, B=0.
3. **Leave other cells unchanged**: D, E, F, G, H, I remain as original.
4. **Construct new board**: `000111000`.

## Cautions
- Rules from **state-prediction-p08-h11** and **state-prediction-p08-h04** suggest no neighbor effects, but **state-prediction-p08-h12** provides explicit neighbor rules for g3.
- Ensure neighbor boundaries are respected (e.g., right neighbor of column 3 is ignored).
- Changes are applied simultaneously using original board values; do not trigger chained clicks.

Current observations and environment feedback always override this skill.