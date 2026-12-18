---
name: state-prediction-p02-h16
description: |
  Skill for P02: Transition Rules for Glyphs g1, g3, and g2 (with g2 unresolved)
---

# Skill for P02: Transition Rules for Glyphs g1, g3, and g2 (with g2 unresolved)

## Purpose
Define transition rules for glyphs g1, g3, and g2 based on cell clicks, with g2 behavior unresolved.

## When to Use
When handling cell clicks for glyphs g1, g3, or g2 in the P02 task. For g2, use this skill when further experimentation is needed.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g3, or g2)
- The clicked cell's current value (0 or 1)
- The cell's position on the board (row, column)

## Workflow
1. **For g1 or g3:**  
   [reuse skill: toggle-cell | when: clicking g1 or g3 | provides: toggle cell value]  
   - Flip the clicked cell's value (0→1 or 1→0) using the `toggle-cell` skill.  
   - Leave all neighboring cells unchanged.  

2. **For g2:**  
   - No clicks on g2 buttons were recorded in the trajectory.  
   - No state changes involving g2 cells were observed.  
   - Cannot infer rules for g2 based on the provided data. Further experiments are required to determine its behavior.  

## Verification
- **For g1/g3:** Confirm the clicked cell's value has changed and no neighbors were modified.  
- **For g2:** Verify no actions were taken due to unresolved behavior.  

## Constraints / Guardrails
- **g1/g3:** No boundary-specific behavior; applies simultaneously to all cells.  
- **g2:** Cannot predict behavior without additional data.  

## Output
- **For g1/g3:** The clicked cell's value is inverted (0↔1) with no changes to other cells.  
- **For g2:** No action taken due to unresolved rules.
