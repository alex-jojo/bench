# Predict Next Board State for P06

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 board with glyphs g1/g2/g3 following specific flip rules

## Possible Strategies
1. Identify clicked cell's glyph and value from observation
2. Apply glyph-specific transition rules using original board state
3. Update clicked cell and neighbors based on rule tables
4. Generate final board state with simultaneous updates

## Retrieved Lessons
- **state-prediction-p06-h03**: Confirmed that g2 with value 0 flips self and up neighbor (if exists)
- **state-prediction-p06-h10**: Clarified that boundary clipping applies to neighbor selection
- **state-prediction-p06-h06**: Emphasized using original board state for all calculations

## Execution Checklist
1. **Verify input**: 
   - Clicked cell: A (row 1, column 1)
   - Glyph: g2
   - Original value: 0
   - Board before click: 001101110

2. **Apply g2 rule for value 0**:
   - Flip clicked cell (A) from 0 → 1
   - Check for up neighbor (row 0, column 1) - out of bounds
   - No other neighbors affected

3. **Update board state**:
   - Only A changes from 0 → 1
   - All other cells remain unchanged

4. **Generate final board**:
   - New state: 101111010

## Cautions
- Always use original board values for calculations
- Boundary clipping applies to all neighbor selections
- No chained clicks - only apply changes from single click
- Rules are glyph/value-specific (g2/0 ≠ g2/1)

Current observations and environment feedback always override this skill.