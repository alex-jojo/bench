---
name: state-prediction-p08-h08
description: |
  Skill for Instance P08 with toggling delegation
---

# State Prediction for Instance P08

## Purpose
Predict board state changes for Instance P08 using glyph-specific rules with atomic toggle delegation

## When to Use
For solving Instance P08 puzzles with observed glyph behaviors and boundary constraints

## Inputs / Expected Context
- Current board state (9-cell grid with values 0/1)
- Clicked cell position (A-I)
- Glyph type of clicked cell (g1, g2, g3)
- Cell value before click (0 or 1)

## Workflow
1. Identify clicked cell's glyph and current value
2. [reuse skill: toggle-cell-value | when: any cell click | provides: base value inversion]
3. For g1/g2: Apply only the base toggle (no neighbor effects)
4. For g3: 
   - If toggling from 1: Also toggle right neighbor (if in bounds)
   - Use original board state for simultaneous updates
5. Clip changes at board boundaries

## Verification
Confirm:
- Base cell value is inverted via toggle-cell-value
- g3 neighbor toggles (when applicable) match observed patterns
- No unintended chained operations

## Constraints / Guardrails
- Only g3 affects neighbors (right-side only)
- No evidence for g1/g2 behavior on 1-state clicks
- Boundary clipping: No out-of-grid modifications
- All changes use original board state

## Output
Predicted board state after applying glyph-specific rules with atomic toggle operation
