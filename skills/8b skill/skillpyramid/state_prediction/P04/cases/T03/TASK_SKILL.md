# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a button with glyph g2 when the clicked cell is 0, applying glyph-specific transition rules and neighbor interactions.

## Possible Strategies
1. Identify the clicked cell's glyph (g2) and its original value (0).
2. Apply transition rules for g2: flip the clicked cell and its right neighbor (if exists).
3. Use neighbor_table_00_01_10_11 to determine neighbor updates based on (clicked, neighbor) value pairs.
4. Simultaneously update all affected cells using the original board state.

## Retrieved Lessons
- **Glyph-specific rules**: For g2, clicking a 0 flips the cell and its right neighbor (as observed in state-prediction-p04-h14).
- **Neighbor interactions**: Use the original board state to calculate updates, clipping out-of-bound neighbors (as per state-prediction-p04-h12).
- **Simultaneous updates**: Apply all changes based on pre-click values to avoid chained effects (as described in the task instruction).

## Execution Checklist
1. **Verify Clicked Cell**: Confirm button H (row 3, column 2) has glyph g2 and original value 0.
2. **Apply Rule for g2**: 
   - Flip the clicked cell (H) from 0 → 1.
   - Flip the right neighbor (I) from 0 → 1.
3. **Boundary Check**: Ensure I is within bounds (column 3, valid).
4. **Generate New State**: 
   - A=0, B=1, C=0, D=0, E=0, F=1, G=0, H=1, I=1.
   - Resulting board state: `010001011`.

## Cautions
- **Original State Dependency**: Always use the board state before the click for calculations.
- **Neighbor Scope**: Only flip the right neighbor for g2; no other interactions are defined.
- **Boundary Clipping**: Skip neighbor updates if out of bounds (e.g., rightmost column).

Current observations and environment feedback always override this skill.