# Predict Next Board State for P08 g3 Click

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for instance P08 when clicking glyph g3 on cell F with value 1

## Possible Strategies
1. Apply toggle-cell-value to clicked cell F (value 1 → 0)
2. Check g3 rules for value 1: flip right neighbor if within bounds
3. Apply changes simultaneously using original board state
4. Clip changes at board boundaries

## Retrieved Lessons
- Toggle-cell-value provides base mechanism for value inversion
- State-prediction-p08-h18 establishes g3 rule: when clicked cell is 1, flip right neighbor if exists
- State-prediction-p08-h08 confirms boundary clipping and simultaneous updates

## Execution Checklist
1. Confirm clicked cell F has value 1 (original board: "010111110")
2. Apply toggle-cell-value to F: 1 → 0
3. Check for right neighbor of F (column 3 is rightmost, no neighbor)
4. Apply changes to original board state simultaneously
5. Final board: "010110110"

## Cautions
- No evidence of chained clicks or additional effects for g3 when value is 1
- Boundary clipping prevents out-of-grid modifications
- Always use original board state for simultaneous updates

Current observations and environment feedback always override this skill.