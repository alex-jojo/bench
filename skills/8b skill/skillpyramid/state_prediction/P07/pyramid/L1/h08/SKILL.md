---
name: state-prediction-p07-h08
description: |
  Skill for Puzzle Instance P07 with reusable basic flip operation
---

# Skill for Puzzle Instance P07

## Purpose
Apply glyph transition rules for Puzzle Instance P07 using a reusable basic flip operation for g1/g2 cells.

## When to Use
- Clicking a button with glyph g1, g2, or g3
- Requires neighbor interaction rules for g2/g3
- Needs core cell flipping without neighbor effects

## Inputs / Expected Context
- Button glyph (g1, g2, or g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- Clicked cell position (for neighbor calculations)

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph
2. **Core Flip**: [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 cell click | provides: cell toggle without neighbors]
3. **Neighbor Interaction**:
   - For g2: If clicked cell is 1, toggle right neighbor using neighbor_table_01_11
   - For g3: If clicked cell is 0, toggle left neighbor using neighbor_table_00_10
4. **Apply Simultaneously**: Execute all changes using the original board state

## Verification
- Confirm clicked g1/g2 cell is flipped via basic-flip
- Validate neighbor toggles match rule-specific tables
- Ensure operations use original board state

## Constraints / Guardrails
- Only applies to g1/g2 cells for core flip (g3 uses separate neighbor logic)
- Neighbor interactions require explicit rule-based tables
- Must use original board state for simultaneous updates
- Boundary cells use default toggle behavior from basic-flip

## Output
- Updated board state with:
  - Flipped g1/g2 cell via basic-flip
  - Optional neighbor toggles per g2/g3 rules
  - All changes applied from original state
