---
name: state-prediction-p01-h14
description: |
  Skill: Toggle Clicked Cell with Glyph-Specific Neighbor Rules
---

# Skill: Toggle Clicked Cell with Glyph-Specific Neighbor Rules

## Purpose
Flips the value of a clicked cell between 0 and 1, then applies glyph-specific neighbor rules for g3. This skill delegates the base toggle operation to a reusable skill and handles glyph-specific logic.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked
- For base toggle operation followed by glyph-specific neighbor rules

## Inputs / Expected Context
- The clicked cell's current value (0 or 1)
- The cell's glyph type (g1, g2, or g3)
- The original board state for simultaneous updates

## Workflow
1. **Identify the clicked cell's glyph** (g1, g2, or g3)
2. [reuse skill: toggle-clicked-cell | when: identified glyph | provides: toggle clicked cell]
3. **Apply glyph-specific neighbor rules**:
   - For g3: Toggle left neighbor if clicked cell was 1 (original value)
   - For g1/g2: No additional neighbor changes
4. **Apply the update simultaneously** using the original board state

## Verification
- Confirm the clicked cell's value has flipped
- Validate glyph-specific neighbor changes (if any)
- Ensure all updates use the original board state

## Constraints / Guardrails
- **Base toggle**: Must use [toggle-clicked-cell] for consistent behavior
- **Glyph specificity**: g3's neighbor rules are applied after the base toggle
- **Boundary handling**: Cells at edges have no additional constraints
- **No chained effects**: All changes are applied simultaneously

## Output
- The clicked cell's value is flipped (0↔1)
- Glyph-specific neighbor changes (if any) are applied
- All other cells remain unchanged
