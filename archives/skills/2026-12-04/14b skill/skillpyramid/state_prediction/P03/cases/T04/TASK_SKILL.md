# Predict Glyph Transition State

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State prediction for glyph-based puzzles with value-dependent neighbor toggling (task class: state_prediction_glyph_puzzles)

## Possible Strategies
Apply glyph-specific transition rules based on clicked cell's value, toggle neighbors using value-dependent logic, and update board state with simultaneous changes.

## Retrieved Lessons
- **glyph-value-neighbor-toggle-pattern**: Abstract pattern for value-dependent neighbor toggling in glyph-based puzzles
- **value-dependent-neighbor-toggle-schema**: High-level schema for handling value-dependent transitions
- **state-prediction-p03-h05**: Instance-specific knowledge for P03 showing g3 toggles itself and specific neighbors based on pre-click value

## Execution Checklist
1. **Identify clicked cell** (D) and its **pre-click value** (0)
2. **Apply glyph-specific rule for g3**:
   - Toggle **clicked cell itself** (D: 0 → 1)
   - If clicked cell is **0**, toggle cell **two columns to the right** (F: 1 → 0)
3. **Clip changes at board boundaries** (no out-of-bounds toggles)
4. **Apply all changes simultaneously** using the original board state (111011101)

## Cautions
- Rules apply **independently of the goal** and **remaining clicks**
- **Do not assume** neighbor effects for untested cases
- Ensure **no chained clicks** or **post-click state dependencies**

Current observations and environment feedback always override this skill.