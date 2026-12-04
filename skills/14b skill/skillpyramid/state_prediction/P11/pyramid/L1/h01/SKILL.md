---
name: state-prediction-p11-h01
description: |
  Provisional Skill for Instance P11 with toggling delegation
---

# Provisional Skill for Instance P11

## Glyph g3: Toggle (0 ↔ 1)
**Evidence**:  
- Clicking **I (g3)** on value `0` → toggled to `1` (Trajectory H01, Step 1).  
- Clicking **H (g3)** on value `1` → toggled to `0` (Trajectory H01, Step 4).  

**Application**:  
[reuse skill: cell-toggle | when: any g3 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]  
This rule applies to all `g3` cells (A, H, I) regardless of position.  

---

## Glyph g2: Toggle (0 ↔ 1) via cell-toggle  
**Evidence**:  
- Clicking **E (g2)** on value `0` → set to `1` (Trajectory H01, Step 2).  
- Clicking **D (g2)** on value `0` → set to `1` (Trajectory H01, Step 3).  

**Application**:  
[reuse skill: cell-toggle | when: any g2 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]  
When a cell with glyph `g2` is clicked, the cell-toggle skill inverts its value (0 ↔ 1). No evidence exists for the effect of clicking `g2` on a `1` cell. This behavior may differ when the cell is `1`, but it is untested in this trajectory.  

---

## Glyph g1: Toggle (0 ↔ 1) via cell-toggle  
**Evidence**:  
- Clicking **F (g1)** on value `0` → set to `1` (Trajectory H01, Step 5).  

**Application**:  
[reuse skill: cell-toggle | when: any g1 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]  
When a cell with glyph `g1` is clicked, the cell-toggle skill inverts its value (0 ↔ 1). No evidence exists for the effect of clicking `g1` on a `1` cell. This behavior may differ when the cell is `1`, but it is untested in this trajectory.  

---

## Summary of Uncertainties  
- **g1 and g2**: Their behavior on `1` cells is **untested** and remains unknown.  
- **g3**: Fully confirmed (toggle behavior) based on two distinct clicks (0 → 1 and 1 → 0).  
- **Neighboring cells**: No evidence of indirect effects (e.g., toggling neighbors) in this trajectory. All observed changes were to the clicked cell only.  

This skill applies to all boards with the same glyph assignments and transition rules.
