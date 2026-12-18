---
name: state-prediction-p10-h12
description: |
  Skill for Instance P10 with reused toggle operation
---

# Skill for Instance P10

## Glyph Transition Rules

### g1 (Buttons: B, D, H)
**Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Application**: [reuse skill: toggle-clicked-cell | when: g1 cell clicked | provides: cell toggle]  

### g2 (Buttons: E, F, G)
**Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Application**: [reuse skill: toggle-clicked-cell | when: g2 cell clicked | provides: cell toggle]  

### g3 (Buttons: A, C, I)
**Rule**: Clicking a g3 cell toggles its value (0→1 or 1→0). Neighbors are unchanged.  
**Application**: [reuse skill: toggle-clicked-cell | when: g3 cell clicked | provides: cell toggle]  

## Application Procedure
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Trigger the toggle operation** via [reuse skill: toggle-clicked-cell | when: glyph cell clicked | provides: cell toggle].  
4. **Verify the clicked cell's value has been inverted**.  

## Uncertainties
- The problem mentions neighbor-dependent rules, but the observed transitions show no neighbor changes. This could indicate that the rules are simpler than described, or the trajectory lacks sufficient data to infer neighbor effects.  
- The terminal reward (0) in the trajectory does not confirm rule correctness, as it depends on the goal, not the transition logic.  

## Conclusion
The skill delegates the core toggle operation to `toggle-clicked-cell` while retaining glyph-specific context. This preserves task-specific logic about glyph types (g1/g2/g3) and boundary handling while reusing the shared toggle mechanism.
