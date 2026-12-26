# Predict Next Board State for Instance P05

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
State-transition prediction for 3x3 grid with glyphs g1, g2, g3 based on observed rules

## Possible Strategies
Apply glyph-specific rules using original board state, clip at boundaries, and apply simultaneous changes

## Retrieved Lessons
- **g2-self-toggle-and-g3-right-flip**: Confirmed that g3 flips self and right neighbor when clicked on 1, but no explicit rule for 0. However, "state-prediction-p05-h16" explicitly states g3 flips self and right neighbor when clicked on 0.
- **state-prediction-p05-h16**: Provides explicit rules for g3: 0 → flip self and right neighbor; 1 → flip self, right neighbor, and right-of-right neighbor.

## Execution Checklist
1. **Identify clicked cell** (E, row 2, column 2) and its glyph (g3)
2. **Check original value** (0) from input
3. **Apply g3 rule for 0**: 
   - Flip clicked cell (E) from 0 → 1
   - Flip right neighbor (F) from 0 → 1
4. **Clip at boundaries**: F is valid (column 3)
5. **Generate final board** using original values for all updates

## Cautions
- Must use original board values for all calculations
- Do not apply chained clicks or subsequent rules
- g3 behavior when clicked on 0 is inferred from "state-prediction-p05-h16" despite limited evidence

Current observations and environment feedback always override this skill.