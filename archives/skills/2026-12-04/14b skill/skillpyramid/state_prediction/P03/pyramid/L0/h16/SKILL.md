---
name: state-prediction-p03-h16
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Observations**: No clicks on g1 buttons (B, H, I) occurred in the trajectory. Their values remained unchanged (B=0, H=1, I=0) in the initial and terminal states.  
**Supported Rule**: *No evidence from this trajectory to determine g1's transition rule.*  
**Application**: Cannot infer behavior; further observations required.

---

## Glyph g2
**Observations**:  
- **Step 1**: Clicked **C** (g2, value 0). Result: C toggled to 1.  
**Supported Rule**: *Clicking a g2 cell toggles its state (0→1 or 1→0).*  
**Application**: When a g2 cell is clicked, its value flips. Neighboring cells remain unchanged.  
**Uncertainty**: Only one example observed; cannot confirm if rule applies to all g2 cells or if other conditions (e.g., neighboring states) affect behavior.

---

## Glyph g3
**Observations**:  
- **Step 2**: Clicked **G** (g3, value 1). Result: G toggled to 0.  
- **Step 3**: Clicked **E** (g3, value 1). Result: E toggled to 0.  
- **Step 4**: Clicked **D** (g3, value 0). Result: D toggled to 1.  
**Supported Rule**: *Clicking a g3 cell toggles its state (0→1 or 1→0).*  
**Application**: When a g3 cell is clicked, its value flips. Changes occur simultaneously and independently of neighboring cells.  
**Boundary Handling**: No evidence of boundary effects; changes are confined to the clicked cell.

---

## Summary
- **g3** has a confirmed toggle rule based on multiple examples.  
- **g2** shows a tentative toggle rule but requires further testing.  
- **g1** has no observed transitions in this trajectory.  

**Trajectory ID**: H16.  
**Unresolved Cases**: g1's behavior, g2's potential interaction with neighboring cells.
