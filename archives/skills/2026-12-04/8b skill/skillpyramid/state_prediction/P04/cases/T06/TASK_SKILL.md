# Glyph Transition Prediction for g3 Click (Instance P04)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state transition when clicking a g3 glyph on a 3x3 grid with state-dependent neighbor toggling and boundary clipping.

## Possible Strategies
1. Verify the clicked cell (E) has glyph g3 and pre-click value 1
2. Apply g3 transition rules: toggle cell itself and left neighbor (D)
3. Enforce simultaneous updates using original board state
4. Clip boundary changes (no effect for center cell)

## Retrieved Lessons
- state-prediction-p04-glyph-transition: 
  - g3 toggles cell and left neighbor when value is 1
  - All changes use original board state
  - Boundary clipping ensures valid neighbor operations

## Execution Checklist
- Confirm clicked cell E has glyph g3 and pre-click value 1
- Identify left neighbor D (row 2, column 1)
- Toggle original values of E (1→0) and D (1→0)
- Keep all other cells unchanged
- Verify no chained clicks or boundary overflows

## Cautions
- Ensure all toggles use original board state (010111110)
- Left neighbor D is always valid for center cell E
- No additional effects beyond specified toggles
- Final state will be 010001110

Current observations and environment feedback always override this skill.