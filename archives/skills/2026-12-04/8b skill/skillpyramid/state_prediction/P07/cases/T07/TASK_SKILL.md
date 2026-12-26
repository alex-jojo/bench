# Predict Board State for Glyph g3 Click (Value 1)

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a glyph g3 cell with pre-click value 1, applying glyph-specific transition rules.

## Possible Strategies
1. Confirm the clicked cell's pre-click value (1) using the original board state
2. Toggle the cell's state (0 ↔ 1) using atomic operation
3. Apply glyph-specific transition rules for g3:
   - Toggle self (via toggle-cell-state)
   - Toggle left and right neighbors (if they exist)
4. Verify boundary clipping and neighbor state preservation

## Retrieved Lessons
- **toggle-cell-state**: Provides foundation for state inversion (0 ↔ 1) without neighbor changes
- **state-prediction-p07-h06**: Defines g3 transition rules:
  - Clicking g3 value 1 toggles self, left, and right neighbors
  - Applies to all g3 cells with value 1
  - Ignores out-of-bounds neighbors
- **state-prediction-p07-h08**: Confirms glyph-specific rule application after state inversion

## Execution Checklist
1. **Verify pre-click value**: Confirm cell B (g3) is 1 in original board "010101010"
2. **Toggle cell state**: 
   - Apply [toggle-cell-state] to B (value 1 → 0)
   - Keep other cells unchanged
3. **Apply g3 rules**:
   - Toggle left neighbor A (0 → 1)
   - Toggle right neighbor C (0 → 1)
   - Ignore out-of-bounds neighbors (none for B)
4. **Simultaneous update**: Apply all changes based on original board state
5. **Boundary check**: Confirm no invalid neighbor accesses

## Cautions
- State-dependent rules: Same glyph may behave differently based on pre-click value
- Atomic operation isolation: Ensure all changes use original board state
- Neighbor rules: Left/right toggling may vary for edge cells (not applicable for B in this case)

Current observations and environment feedback always override this skill.