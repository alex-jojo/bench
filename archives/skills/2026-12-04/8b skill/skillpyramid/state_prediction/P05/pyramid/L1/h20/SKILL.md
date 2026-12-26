---
name: state-prediction-p05-h20
description: |
  Skill for Glyph Transitions (Instance P05) with g2 toggle reuse
---

# Skill for Glyph Transitions (Instance P05)

## Purpose
Apply observed glyph transition rules for g1 and g2, delegating g2 toggling to a reusable skill.

## When to Use
- Clicking cells in the 3x3 grid for state prediction tasks (P05).
- Specifically handles g1 and g2 glyphs; g3 behavior is unresolved.

## Inputs / Expected Context
- A cell identifier (A-I) and its current state (0 or 1).
- Task instance P05 with defined glyph rules.

## Workflow
1. Identify the clicked cell's glyph (g1, g2, or g3).
2. For **g1**:
   - If cell is **1**, toggle it to **0**.
   - If cell is **0**, no action (rule unknown).
3. For **g2**:
   ```text
   [reuse skill: state-prediction-p05-g2-toggle | when: clicking a g2 cell | provides: toggles g2 cell]
   ```
4. For **g3**: No defined transition rules (no observed clicks).

## Verification
- Confirm g1 toggling only occurs when cell was **1**.
- Verify g2 toggling occurs regardless of state (0 or 1) via delegated skill.
- Ensure g3 cells remain unchanged (no observed data).

## Constraints / Guardrails
- Only applies to P05 instance rules.
- No effects on neighboring cells or other glyphs.
- Assumes no chained interactions or delayed effects.
- g3 behavior remains undefined.
- Must use original board state for simultaneous updates.

## Output
- g1 cells: 1 → 0 (if clicked when 1), 0 → unchanged.
- g2 cells: 0 ↔ 1 (toggled via reusable skill).
- g3 cells: No output defined (rule unknown).
