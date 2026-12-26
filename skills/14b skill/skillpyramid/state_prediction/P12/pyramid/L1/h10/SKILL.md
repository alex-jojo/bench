---
name: state-prediction-p12-h10
description: |
  Skill for Instance P12 with reusable cell-flip operation
---

# Skill for Instance P12

## Purpose
Apply glyph-specific neighbor rules while delegating the core cell-flip operation to a reusable atomic skill.

## When to Use
For solving Instance P12 puzzles where glyph-specific neighbor effects must be applied after toggling the clicked cell's value.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- The glyph of the clicked cell (g1/g2/g3)
- The original board state for neighbor calculations

## Workflow
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Flip the clicked cell's value** using the atomic operation:  
   [reuse skill: cell-value-flip | when: any cell click | provides: toggled cell value]  
4. **Apply glyph-specific neighbor rules** based on the original board state:  
   - **g1**: Flip only the clicked cell if it was 1 (no evidence for 0)  
   - **g2**: Flip the clicked cell and its **up** and **left** neighbors (if within bounds) if it was 1; flip only the clicked cell if it was 0  
   - **g3**: Flip only the clicked cell if it was 0 (no evidence for 1)  
5. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).  
6. **Update all cells simultaneously** based on the original board state.  

## Verification
Confirm the clicked cell's value was toggled via the atomic operation, and verify neighbor changes match the glyph-specific rules using the original board state.

## Constraints / Guardrails
- Neighbor rules depend on the original board state before any clicks  
- Only the clicked cell is flipped via the atomic operation  
- Unconfirmed behaviors for g1 (0) and g3 (1) remain as per evidence  
- Applied simultaneously with no chained reactions  

## Output
Board state with updated cell values according to glyph-specific rules and the atomic cell-flip operation
