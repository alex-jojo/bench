---
name: state-prediction-p12-h06
description: |
  Provisional Skill for Instance P12 with shared toggle operation
---

# Provisional Skill for Instance P12

## Purpose
Apply glyph-specific state modification rules for instance P12 using a shared cell-toggle operation

## When to Use
When executing state prediction for instance P12 with known glyph-specific rules

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Pre-click value of the clicked cell (0 or 1)

## Workflow
1. Identify the clicked cell's glyph type and pre-click value
2. [reuse skill: cell-toggle | when: cell clicked | provides: self-value inversion]
3. For **g1**:
   - If pre-click value was **0**, flip the cell below (if within bounds)
   - If pre-click value was **1**, flip the cell to the right (if within bounds)
4. For **g2**:
   - If pre-click value was **0**, no additional changes
   - If pre-click value was **1**, apply unknown rule (requires further observation)
5. For **g3**:
   - No additional changes beyond the cell-toggle

## Verification
- Confirm cell-toggle executed correctly (0 ↔ 1 inversion)
- For g1, verify neighbor cell modifications match pre-click value
- For g2, confirm no changes when pre-click value was 0
- For g3, confirm no changes beyond cell-toggle

## Constraints / Guardrails
- Only apply glyph-specific rules after executing cell-toggle
- Do not modify cells outside the board boundaries
- For g2 (1 case), avoid assumptions about unknown rule effects
- Apply all changes simultaneously using original board state

## Output
Board state with cell values updated according to glyph-specific rules and cell-toggle operation
