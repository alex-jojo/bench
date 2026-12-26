# Predict Board State After g2 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after clicking a g2 glyph cell with value 1 using state-dependent toggle rules and simultaneous updates.

## Possible Strategies
1. Verify clicked cell (D) is g2 glyph and has value 1
2. Apply g2 transition rules: toggle itself only for value 1
3. Calculate new state using original board values
4. Clip boundary accesses and apply changes simultaneously

## Retrieved Lessons
- Use unified glyph transition rules with state-dependent toggling and boundary clipping
- Apply all changes simultaneously using original board state
- Clip boundary accesses when accessing neighbors

## Execution Checklist
- Confirm clicked cell (D) is g2 glyph with value 1
- Apply g2 rule for value 1: toggle itself only
- Use original board state (100110011) for calculations
- Flip D's value from 1 to 0
- Maintain other cells unchanged
- Verify final state is 100010011

## Cautions
- Ensure all changes are applied simultaneously from original state
- No diagonal interactions; only up/down/left/right neighbors
- Boundary cells (A, C, G, I) have fewer neighbors
- Value-dependent neighbor interactions must follow glyph-specific rules

Current observations and environment feedback always override this skill.