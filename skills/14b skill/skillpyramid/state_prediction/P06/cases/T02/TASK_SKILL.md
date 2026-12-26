# Predict Board State for P06 Instance

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for 3x3 board with glyph-specific transition rules (g1, g2, g3)

## Possible Strategies
Apply glyph-specific transition rules to the clicked cell and its neighbors, using original board values and simultaneous updates

## Retrieved Lessons
- state-prediction-p06-h03: Confirms g1 rules (flip self, right, and down when value=1)
- state-prediction-p06-h10: Additional context on neighbor update patterns for different glyphs
- state-prediction-p06-h06: Emphasizes simultaneous application of changes using original board state

## Execution Checklist
1. Identify the clicked cell (E) and its glyph (g1)
2. Check the clicked cell's original value (1)
3. Apply g1 rule for value=1:
   - Flip self (E)
   - Flip right neighbor (F)
   - Flip down neighbor (H)
4. Use original values for all calculations:
   - E: 1 → 0
   - F: 0 → 1
   - H: 1 → 0
5. Keep all other cells unchanged
6. Combine results in A-B-C-D-E-F-G-H-I order

## Cautions
- Rules assume no boundary clipping issues in this case
- Changes must be applied simultaneously using original values
- No chained clicks or additional effects beyond specified rules

Current observations and environment feedback always override this skill.