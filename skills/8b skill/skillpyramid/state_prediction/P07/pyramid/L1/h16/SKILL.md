---
name: state-prediction-p07-h16
description: |
  Skill for Instance P07 with reuse of basic flip operation
---

# Skill for Instance P07 with Reuse of Basic Flip

## Purpose
Solve the P07 instance using a combination of basic cell flipping and g3-specific neighbor rules.

## When to Use
- Solving the P07 instance with its specific glyph rules
- When needing to flip g1/g2 cells using a reusable operation
- When handling g3 cells with conditional left neighbor flips

## Inputs / Expected Context
- Button glyph (g1/g2/g3)
- Current cell value (0 or 1)
- Board state (for neighbor verification)
- Clicked cell position (A-I)
- [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 click | provides: cell flip]

## Workflow
1. **Identify Glyph**: Confirm the clicked button's glyph (g1, g2, or g3)
2. **Check Value**: Read the original value (0 or 1) of the clicked cell
3. **Apply Rule Based on Glyph**:
   - **For g1 or g2**: [reuse skill: state-prediction-p07-basic-flip | when: g1/g2 click | provides: cell flip]
   - **For g3**: 
     - Flip the clicked cell
     - If original value was 1, flip the left neighbor (if it exists)
4. **Simultaneous Updates**: Execute all changes using the original board state
5. **Boundary Handling**: Clip at edges (no action for non-existent neighbors)

## Verification
- Confirm g1/g2 cells flip using basic-flip
- Validate g3 cells flip with left neighbor effect when original value was 1
- Ensure all changes use the pre-click board state

## Constraints / Guardrails
- Only applies to P07 instance configuration
- g3 neighbor rules only affect left neighbors
- Basic-flip handles g1/g2 flipping without neighbor effects
- No chaining or sequential updates

## Output
- Updated board state with:
  - Flipped g1/g2 cells (via basic-flip)
  - Flipped g3 cells and their left neighbors (when applicable)
