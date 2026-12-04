# Glyph Click State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the final board state after clicking a specific glyph cell (g2) with a known pre-click value (1) using value-dependent neighbor toggling rules.

## Possible Strategies
1. Identify the clicked glyph (g2) and its pre-click value (1)
2. Apply glyph-specific toggle rules from the "glyph-value-neighbor-toggle-pattern" schema
3. Clip changes at board boundaries and apply all changes simultaneously

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Value-dependent neighbor toggling mechanism where g2 toggles itself and specific neighbors (left/up) only if value is 1
- **value-dependent-neighbor-toggle-schema**: High-level schema for value-based state transitions with glyph-specific rules
- **state-prediction-p03-h05**: Instance-specific pattern recognition showing g2 toggles itself and potentially other cells when value is 1

## Execution Checklist
1. Confirm the clicked cell (C) has glyph g2 and pre-click value 1
2. Toggle the clicked cell (C) from 1 → 0
3. Toggle left neighbor (B) from 1 → 0 (since it exists)
4. Do not toggle up neighbor (non-existent, row 1 is top boundary)
5. Leave all other cells unchanged
6. Apply changes simultaneously to original board state

## Cautions
- Rules apply independently of the goal and remaining clicks
- Neighbor effects are value-dependent and glyph-specific (g2 toggles left/up only if value is 1)
- Do not assume neighbor effects for untested cases (e.g., g2 on 0)

Current observations and environment feedback always override this skill.