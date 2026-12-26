---
name: g2-self-toggle-and-g3-right-flip
description: |
  Merged atomic rules for g2 and g3 glyphs in Instance P05
---

# Merged Atomic Rules for Glyphs g2 and g3

## Purpose
Define reusable atomic operations for g2 (self-toggle) and g3 (self-right-flip) based on consistent observations across multiple trajectories.

## When to Use
Apply when processing clicks on g2 or g3 cells in Instance P05, where:
- g2 cells always toggle themselves regardless of initial state
- g3 cells flip themselves and right neighbor when value is 1

## Inputs / Expected Context
- A 3x3 grid with cells labeled A-I
- Current cell values (0 or 1)
- Clicked cell's glyph (g2 or g3)
- Original value of clicked cell before click

## Workflow
1. **Identify clicked cell's glyph and original value**
2. **For g2 cells**:
   - Toggle the clicked cell's value (0 ↔ 1)
   - No neighbor changes
3. **For g3 cells**:
   - If original value is 1:
     - Flip the clicked cell to 0
     - Toggle the right neighbor (if within bounds)
   - If original value is 0:
     - Flip the clicked cell to 1
     - No neighbor changes
4. Apply all changes simultaneously using original values

## Verification
- g2 cells: Confirm self-toggle (0→1 or 1→0) with no neighbor changes
- g3 cells: When value is 1, verify self-flip and right-neighbor toggle (if applicable)

## Constraints / Guardrails
- Only applies to g2 and g3 glyphs
- Right neighbor operations clip at board boundaries
- Does not handle g1 rules (insufficient or conflicting data)
- No chained click triggers

## Output
- Updated cell values following the defined atomic operations for g2 and g3 glyphs
