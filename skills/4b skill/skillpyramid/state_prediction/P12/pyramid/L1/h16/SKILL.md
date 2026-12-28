---
name: state-prediction-p12-h16
description: |
  Skill Output with reuse of cell-flip-base for universal cell flipping
---

### Skill Output

**Supported Rules:**

**g1:**  
- [reuse skill: cell-flip-base | when: clicked cell is g1 | provides: cell flip]  
- No neighbors are affected.  
- **Evidence:** Clicking I (g1) changes from 0 → 1 (first step), and clicking I again changes from 1 → 0 (fourth step).  

**g2:**  
- [reuse skill: cell-flip-base | when: clicked cell is g2 | provides: cell flip]  
- If the clicked cell was 1, the left neighbor flips.  
- **Evidence:**  
  - Clicking E (g2) changes E from 1 → 0 and D from 1 → 0 (second step).  
  - Clicking D (g2) changes D from 1 → 1 (no flip) but C from 0 → 1 (fifth step).  
  - This suggests the rule applies only when the clicked cell is 1, but the observed behavior is inconsistent.  

**g3:**  
- [reuse skill: cell-flip-base | when: clicked cell is g3 | provides: cell flip]  
- No neighbors are affected.  
- **Evidence:** Clicking C (g3) changes from 1 → 0 (third step), and clicking G (g3) changes from 0 → 1 (seventh step).  

**Unresolved Cases:**  
- **g2** behavior is inconsistent. In the fifth step, clicking D (g2) does not flip the clicked cell, but the left neighbor flips. This contradicts the hypothesis that the clicked cell always flips.  
- **Boundary conditions** for g2 are unclear (e.g., clicking a corner cell like I with g2).  

**Application Procedure:**  
1. [reuse skill: cell-flip-base | when: any click | provides: cell flip]  
2. Apply glyph-specific neighbor rules independently.  

**Citations:**  
- Trajectory ID: H16  
- Steps: 1, 2, 3, 4, 5, 7  
- Terminal reward: 0 (goal not matched)  

**Uncertainty:**  
- The rule for g2 is not fully consistent. Further observations are needed to clarify its behavior.

# Cell-Flip Base Operation

## Purpose
Universal capability to flip the clicked cell's state (0 ↔ 1) as a base operation across all glyphs.

## When to Use
- When a cell is clicked and needs its state toggled.
- As a foundational operation for glyph-specific neighbor effects.

## Inputs / Expected Context
- Clicked cell's glyph (g1/g2/g3)
- Clicked cell's original state (0 or 1)

## Workflow
1. [reuse skill: cell-flip-base | when: any click | provides: cell flip]
2. Apply glyph-specific neighbor rules independently.

## Verification
- Confirm the clicked cell's value has toggled (0 ↔ 1).
- Verify no unintended state changes to non-clicked cells.

## Constraints / Guardrails
- This base operation does not modify neighbors.
- Glyph-specific rules handle neighbor effects (e.g., g1 affects right/down, g2 affects up/left, g3 affects left/down).
- Boundary conditions (out-of-bounds neighbors) are ignored.

## Output
- Clicked cell's value flipped (0 ↔ 1).
- Neighbor states unchanged unless defined by glyph-specific rules.
