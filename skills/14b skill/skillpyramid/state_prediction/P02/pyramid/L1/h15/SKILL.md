---
name: state-prediction-p02-h15
description: |
  Skill for Instance P02 with reused glyph state transitions
---

# Skill for Instance P02

## Glyph g1
**Rule**: Clicking a `g1` button toggles the cell's value (0 ↔ 1), with potential neighbor effects based on the original value.  
**Evidence**:  
- **Step 3**: Clicked `F` (g1) on value `0` → toggled to `1`.  
- **Step 8**: Clicked `F` (g1) on value `1` → toggled to `0`.  
**Application**: [reuse skill: glyph-state-conditional-toggle | when: g1 click | provides: conditional neighbor toggles]

---

## Glyph g2
**Rule**: Clicking a `g2` button toggles the cell's value (0 ↔ 1), but the effect when clicking a `1` is **untested**.  
**Evidence**:  
- **Step 5**: Clicked `D` (g2) on value `0` → toggled to `1`.  
**Application**: [reuse skill: glyph-state-conditional-toggle | when: g2 click | provides: conditional neighbor toggles]

---

## Glyph g3
**Rule**: Clicking a `g3` button toggles the cell's value (0 ↔ 1), with potential neighbor effects based on the original value.  
**Evidence**:  
- **Step 1**: Clicked `B` (g3) on `0` → toggled to `1`.  
- **Step 2**: Clicked `I` (g3) on `1` → toggled to `0`.  
- **Step 4**: Clicked `B` (g3) on `1` → toggled to `0`.  
- **Step 6**: Clicked `G` (g3) on `1` → toggled to `0`.  
- **Step 7**: Clicked `I` (g3) on `0` → toggled to `1`.  
**Application**: [reuse skill: glyph-state-conditional-toggle | when: g3 click | provides: conditional neighbor toggles]

---

## Unresolved Cases
- **g2** clicking a `1`: No evidence in the trajectory. Cannot confirm if it toggles or has a different effect.  
- **g1/g3** neighboring cells: No observed changes to adjacent cells in the trajectory. The rules may involve only self-toggling.  

**Note**: The rules apply to the original board state before changes. All updates occur simultaneously.
