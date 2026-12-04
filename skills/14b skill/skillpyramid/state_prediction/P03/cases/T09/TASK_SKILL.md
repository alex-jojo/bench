# Glyph Click State Prediction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Predict the board state after a single click on a glyph-based cell, applying value-dependent neighbor toggling rules.

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, toggling neighbors according to abstract patterns from retrieved skills.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Clicking a glyph toggles itself and specific neighbors based on pre-click value (0 or 1), with glyph-specific rules.
- **state-prediction-p03-h05**: For g2, clicking a 0 toggles only itself (observed in F), though other cases show inconsistent neighbor effects.
- **value-dependent-neighbor-toggle-schema**: Neighbor toggling occurs only if the clicked cell's value is 1 for g1/g2, and is glyph-specific.

## Execution Checklist
1. **Identify the clicked cell** (F, row 2, column 3) and its **glyph** (g2) and **pre-click value** (0).
2. **Apply g2 rule**: 
   - Only toggle **itself** when value is 0 (per glyph-value-neighbor-toggle-pattern and state-prediction-p03-h05).
   - No neighbor toggling occurs for g2 when value is 0.
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Apply all changes simultaneously** using the original board state before the click.

## Cautions
- **g2's neighbor effects are uncertain** for value 0 (only toggles itself in observed cases).
- **Do not assume** neighbor toggles for g2 when value is 0 unless explicitly observed.
- Rules apply **independently of the goal** and **remaining clicks**.

Current observations and environment feedback always override this skill.