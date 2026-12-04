---
name: value-dependent-neighbor-toggle-schema
description: |
  High-level schema for value-dependent neighbor toggling in glyph-based puzzles
---

# Value-Dependent Neighbor Toggling Schema for Glyph-Based Puzzles

## Purpose
This skill captures the general schema where clicking a glyph toggles its own state and specific neighbors based on the cell's pre-click value, with glyph-specific rules for neighbor effects.

## When to Use
Apply when solving puzzles with glyphs (g1/g2/g3) where clicking a cell toggles its value and potentially affects neighbors, with the effect dependent on the cell's pre-click value (0 or 1).

## Inputs / Expected Context
- A 3x3 grid with glyphs (g1/g2/g3) and binary cell values (0/1)
- A clicked cell's glyph and pre-click value
- No prior knowledge of specific glyph rules (relied on lower-level skills)

## Workflow
1. **Identify the clicked glyph** (g1, g2, or g3) and its **pre-click value** (0 or 1).
2. **Apply the glyph-specific rule**:
   - **g1**: Toggle itself and specific neighbors (right/down) **only if value is 1**.
   - **g2**: Toggle itself and specific neighbors (left/up) **only if value is 1**.
   - **g3**: Toggle itself **regardless of value** (no neighbor effects).
3. **Clip changes at board boundaries** (no out-of-bounds toggles).
4. **Apply all changes simultaneously** using the original board state before the click.

## Verification
- Confirm that toggled cells match the glyph's value-dependent neighbor rules (e.g., g1 toggles right/down when 1, g2 toggles left/up when 1).
- Ensure no unintended neighbor effects occur for untested cases (e.g., g1 on 0, g2 on 0).

## Constraints / Guardrails
- Rules apply **independently of the goal** and **remaining clicks**.
- Neighbor effects are **value-dependent** and **glyph-specific** (e.g., g1 ≠ g2).
- **Do not assume** neighbor effects for untested cases (e.g., g1 on 0, g2 on 0).

## Output
A predicted board state where:
- The clicked cell's value is toggled (0 ↔ 1).
- Specific neighbors (as per glyph rules) are toggled **only if the clicked cell was 1**.
- All changes are applied simultaneously using the original board state.
