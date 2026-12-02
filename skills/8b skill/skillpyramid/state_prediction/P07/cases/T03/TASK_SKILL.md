# Predict Board State After Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph-specific cell with known pre-click value (0/1) using transition rules for g1/g2/g3 glyphs.

## Possible Strategies
1. Confirm clicked cell's pre-click value (0/1) from board state
2. Toggle clicked cell's state (0 ↔ 1) using toggle-cell-state
3. Apply glyph-specific transition rules based on original value:
   - For **g3** (current value 0): Toggle cell to the left
   - For **g3** (current value 1): No neighbor changes
4. Apply all changes simultaneously using original board state

## Retrieved Lessons
- **toggle-cell-state**: Base state inversion for any cell click
- **state-prediction-p07-h08**: Glyph-specific rules for g3 (left toggle on 0 value)
- **state-prediction-p07-h06**: Neighbor toggling follows original board state and boundary clipping

## Execution Checklist
1. Verify clicked cell (B) has glyph g3 and pre-click value 0
2. Toggle cell B (0 → 1) using toggle-cell-state
3. Toggle cell A (left neighbor of B) from 1 → 0
4. Keep all other cells unchanged (C-I remain as 0,1,0,1,1,0,0,0)
5. Confirm final state: A=0, B=1, C=0, D=1, E=1, F=0, G=0, H=0, I=0

## Cautions
- Transition rules vary based on original cell value (0/1) even for same glyphs
- Neighbor effects are not symmetric; g3's 0 value toggles left cell only
- Always apply changes based on original board state before the click
- Boundary cells (like A) have no left neighbor but still follow clipping rules

Current observations and environment feedback always override this skill.