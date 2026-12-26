---
name: state-prediction-p10-h02
description: |
  Skill for Instance P10 with atomic toggle reuse
---

# Skill for Instance P10

## Purpose
Apply glyph-specific rules for toggling cell values and neighbor interactions on a 3x3 board using a shared atomic toggle operation.

## When to Use
When executing specific toggle rules for glyphs g1, g2, and g3 on Instance P10's board state.

## Inputs / Expected Context
- A 3x3 board with cells labeled 0 or 1 (A-I in row-major order)
- Clicked cell identified by position (A-I) and glyph type (g1/g2/g3)
- Pre-click board state to determine original values

## Workflow
1. For **g1**:
   - [reuse skill: toggle-clicked-cell-value | when: cell is g1 | provides: toggle cell value]
   - No neighbor interactions required

2. For **g2**:
   - Check clicked cell's original value:
     - If **0**: 
       - [reuse skill: toggle-clicked-cell-value | when: cell is g2 and value is 0 | provides: toggle cell value]
     - If **1**: 
       - [reuse skill: toggle-clicked-cell-value | when: cell is g2 and value is 1 | provides: toggle cell value]
       - Flip right neighbor (if within bounds) using original values

3. For **g3**:
   - Check clicked cell's original value:
     - If **0**: 
       - [reuse skill: toggle-clicked-cell-value | when: cell is g3 and value is 0 | provides: toggle cell value]
     - If **1**: 
       - [reuse skill: toggle-clicked-cell-value | when: cell is g3 and value is 1 | provides: toggle cell value]
       - Flip left neighbor (if within bounds) using original values

4. Apply all changes simultaneously using original board state
5. Clip at board boundaries for neighbor operations

## Verification
- Confirm toggle-clicked-cell-value is used for base cell flipping
- Validate neighbor interactions match original rules (right for g2, left for g3)
- Ensure no unintended changes beyond specified patterns

## Constraints / Guardrails
- Neighbor operations only occur when cell value is 1
- Boundary clipping must be enforced for edge cells
- Toggle operation is strictly delegated to atomic skill
- No chained click effects are processed

## Output
- Updated board state following glyph-specific toggle rules
- Only specified cell and neighbor (if applicable) modified
- All changes applied simultaneously from original state
