# Glyph State Conditional Toggle for P02

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict board state transitions for instance P02 when clicking a g1 cell with pre-click value 1, applying glyph-specific neighbor toggles using original board state.

## Possible Strategies
1. Verify clicked cell value is 1 (as per task instruction)
2. Apply g1's transition rule for value 1: toggle clicked cell and cell below (if in bounds)
3. Use original board state for simultaneous updates
4. Clip changes at board boundaries

## Retrieved Lessons
- **glyph-state-conditional-toggle**: Core logic for value-dependent glyph toggles (clicking g1 with value 1 toggles cell below)
- **state-prediction-p02-h18**: References shared glyph toggle logic for P02 (g1 toggles cell below when value is 1)
- **state-prediction-p02-h06**: Demonstrates simultaneous updates using original state for g1 toggles

## Execution Checklist
1. Confirm clicked cell (A) has value 1 using original board state "100010110"
2. Toggle clicked cell A (1 → 0)
3. Identify cell below A (D, row 2 column 1)
4. Toggle cell D (0 → 1) based on g1's rule for value 1
5. Leave all other cells unchanged
6. Apply changes simultaneously using original board state
7. Clip at boundaries (no out-of-bounds toggles)
8. Do not trigger chained clicks

## Cautions
- No explicit transition rules provided for g1 when clicked on value 0
- Assumes standard neighbor toggling pattern for g1 (cell below)
- Must avoid chained clicks and apply changes simultaneously using original board state
- No evidence for g1 behavior at board boundaries (bottom row)

Current observations and environment feedback always override this skill.