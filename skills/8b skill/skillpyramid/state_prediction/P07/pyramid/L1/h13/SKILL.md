---
name: state-prediction-p07-h13
description: |
  Applies g1/g2 flip via basic-flip skill and handles g3 toggling with neighbor rules
---

# State Prediction P07 H13 Skill

## Purpose
Handle glyph transitions for g1/g2 using basic-flip and apply custom rules for g3 with neighbor interactions.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires toggling clicked cell and applying specific neighbor rules for g3
- No boundary effects or chained interactions

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- Original state for simultaneous updates

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Apply Basic Flip (g1/g2)**: 
   - [reuse skill: state-prediction-p07-basic-flip | when: glyph is g1/g2 | provides: cell toggle without neighbor effects]
3. **Handle g3 Special Case**:
   - If glyph is g3, toggle the clicked cell (0 ↔ 1)
   - Apply neighbor table based on clicked and neighbor values:
     - 00: 0, 01: 1, 10: 0, 11: 1 (neighbors remain unchanged)
4. **Simultaneous Updates**: Execute all changes using the original board state

## Verification
- Confirm g1/g2 cells are toggled with no neighbor changes
- Validate g3 toggles with correct neighbor table application
- Ensure all updates use pre-click board state

## Constraints / Guardrails
- Only applies to g1, g2, and g3 glyphs
- g3 requires explicit neighbor table application
- No boundary effects or chained interactions
- Must use original board state for all updates

## Output
- Updated board state with:
  - g1/g2 cells flipped (no neighbor changes)
  - g3 cells toggled with neighbor table applied
