# Predict Board State for P04

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the next board state after clicking a button with glyph g2 when the clicked cell is 1, following glyph-specific transition rules.

## Possible Strategies
1. Identify the glyph of the clicked button (g2) and confirm its value (1).
2. Apply the g2 transition rule: flip the clicked cell and its right neighbor (if exists).
3. Use the original board state for simultaneous updates.
4. Clip at boundaries and ensure no chained clicks.

## Retrieved Lessons
- **g2 Transition Rule**: Clicking a g2 cell flips the cell and its right neighbor (if within bounds). This is derived from observed transitions where g2 cells (B, F, H) toggled themselves and their right neighbors when applicable.
- **Boundary Handling**: For rightmost columns (e.g., F in column 3), no right neighbor exists, so only the clicked cell is flipped.
- **Simultaneous Updates**: All changes are applied using the original board state before the click.

## Execution Checklist
1. **Verify Glyph**: Confirm button F has glyph g2 (as per layout: F is g2).
2. **Check Value**: Confirm F's value is 1 (from initial state: 101011001 → F is 1).
3. **Apply Rule**:
   - Flip F (value 1 → 0).
   - No right neighbor for F (column 3), so no additional changes.
4. **Construct New State**: Update F to 0 while keeping other cells unchanged.

## Cautions
- Ensure the original board state is used for all calculations.
- Respect boundary clipping (no out-of-bounds neighbors).
- No chained clicks or intermediate steps; apply all changes simultaneously.

Current observations and environment feedback always override this skill.