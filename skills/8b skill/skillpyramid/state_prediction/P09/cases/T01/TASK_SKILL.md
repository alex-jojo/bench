# Predict Board State for P09 (g2 Clicked as 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 cell with value 1 in a 3x3 grid following transition rules.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and value (1).
2. Apply g2's transition rule: flip the clicked cell only.
3. Preserve all other cells using the original board state.

## Retrieved Lessons
- **glyph-transition-rules-p09** confirms g2's rule: clicking a 1 flips only the clicked cell. No neighbor interactions occur.

## Execution Checklist
- **Verify**: Clicked cell is F (g2) with value 1.
- **Action**: Flip F from 1 → 0.
- **Preserve**: All other cells (A-I excluding F) remain unchanged.
- **Output**: New board state is 110100011.

## Cautions
- Ensure no neighbor interactions occur (g2's rule for 1 only affects the clicked cell).
- Confirm all updates use the original board state (no chained effects).

Current observations and environment feedback always override this skill.