---
name: state-prediction-p11-h20
description: |
  Applies glyph-specific transition rules after toggling the clicked cell using the atomic operation
---

# Skill: Transition Rules for Glyphs g1, g2, and g3

## Purpose
Applies glyph-specific transition rules after toggling the clicked cell using the atomic operation. This skill builds on the core toggle action for all glyphs.

## When to Use
- When applying transition rules for glyphs g1, g2, and g3
- After the clicked cell has been toggled via the atomic operation

## Inputs / Expected Context
- The clicked cell's glyph (g1/g2/g3)
- The clicked cell's original value (0 or 1)
- The board state before any changes
- The result of the atomic toggle operation

## Workflow
1. [reuse skill: toggle-clicked-cell | when: clicked cell is toggled | provides: toggle operation]
2. For **g1**:
   - If clicked value was 0: Flip the clicked cell and its **down neighbor** (if exists)
   - If clicked value was 1: Flip the clicked cell and its **up neighbor** (if exists)
3. For **g2**:
   - Toggle the clicked cell (handled by atomic skill)
   - No observable changes observed in provided data; further observations required
4. For **g3**:
   - If clicked value was 0: Flip the clicked cell and its **right neighbor** (if exists)
   - If clicked value was 1: Flip the clicked cell and its **down-right neighbor** (if exists)

## Verification
- Confirm the clicked cell's value has flipped
- Ensure neighbor interactions match glyph-specific rules
- Validate that only the clicked cell was toggled before applying neighbor changes

## Constraints / Guardrails
- Must use the original board state for all updates
- Neighbor interactions are glyph-specific and conditional
- Atomic toggle operation must be applied first before neighbor modifications

## Output
- The clicked cell's value is flipped (0↔1)
- Glyph-specific neighbor interactions applied based on original values
- All other cells remain unchanged
