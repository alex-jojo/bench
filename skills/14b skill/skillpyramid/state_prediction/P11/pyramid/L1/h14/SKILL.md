---
name: state-prediction-p11-h14
description: |
  Skill for Instance P11: Glyph Transition Rules
---

# Skill for Instance P11: Glyph Transition Rules

## Glyph g1 (e.g., button G)
**Observed Rule**: [reuse skill: cell-toggle | when: clicking a g1 cell with value 0 | provides: toggle clicked cell's value (0 ↔ 1)]  
**Evidence**:  
- Trajectory H14, Step 1: Clicking `G` (g1, value 0) changed it to 1.  
- No evidence for clicking `g1` when it is 1 (e.g., button F in the initial state was 1 but never clicked).  
**Application**:  
- If a `g1` cell is 0, clicking it triggers the `cell-toggle` skill to set it to 1.  
- If a `g1` cell is 1, the effect is **untested** and **unknown**.

---

## Glyph g2 (e.g., buttons D, E, F)
**Observed Rule**: [reuse skill: cell-toggle | when: clicking a g2 cell with value 0 | provides: toggle clicked cell's value (0 ↔ 1)] and set the cell to the **right** (same row, next column) to **1**.  
**Evidence**:  
- Trajectory H14, Step 4: Clicking `D` (g2, value 0) set `D` and `E` to 1.  
- Trajectory H14, Step 5: Clicking `E` (g2, value 0) set `E` and `F` to 1 (F was already 1, but the rule applies regardless).  
**Application**:  
- If a `g2` cell is 0, clicking it triggers the `cell-toggle` skill to set it to 1, and the cell to the right is also set to 1.  
- If a `g2` cell is 1, the effect is **untested** and **unknown**.  
- **Boundary Handling**: If the cell is in the rightmost column (e.g., `I`), the "right" cell is ignored.

---

## Glyph g3 (e.g., buttons H, I)
**Observed Rule**: [reuse skill: cell-toggle | when: clicking any g3 cell | provides: toggle clicked cell's value (0 ↔ 1)]  
**Evidence**:  
- Trajectory H14, Step 2: Clicking `H` (g3, value 0) set it to 1.  
- Trajectory H14, Step 3: Clicking `H` (g3, value 1) set it back to 0.  
**Application**:  
- Clicking a `g3` cell always triggers the `cell-toggle` skill to toggle its value, regardless of its prior state.  
- No untested possibilities for this glyph (rule is fully supported by observations).

---

## Summary of Uncertainty
- **g1 and g2**: Effects of clicking when their value is **1** are **untested**.  
- **g3**: Rule is fully supported by observations and delegated to the `cell-toggle` skill.  
- **Boundary Cases**: g2 rules apply only if the "right" cell exists (e.g., `I` has no right neighbor).  
- **Unresolved Cases**: No evidence for chained transitions or interactions between glyphs.  

This skill applies to any board with these glyphs and their observed behaviors. Use with caution for untested scenarios.
