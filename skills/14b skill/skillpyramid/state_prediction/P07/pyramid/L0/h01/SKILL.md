---
name: state-prediction-p07-h01
description: |
  Skill for Instance P07: State-Transition Rules for Glyphs
---

# Skill for Instance P07: State-Transition Rules for Glyphs

## Glyph g1
**Evidence**:  
- Clicking **I** (g1, value 1) flipped it to 0 with no other changes.  
- Clicking **G** (g1, value 1) flipped it to 0 with no other changes.  

**Rule**:  
When a **g1** cell is clicked, it **toggles its own value** (0 ↔ 1). No neighbors are affected, regardless of the clicked cell's original value.  

**Application**:  
- Click any **g1** cell. The cell's value flips.  
- No changes to neighboring cells.  

---

## Glyph g3  
**Evidence**:  
- Clicking **B** (g3, value 1) flipped it to 0 and toggled **A** (left neighbor, value 0 → 1).  
- Clicking **B** (g3, value 0) flipped it to 1 with no changes to neighbors.  

**Rule**:  
When a **g3** cell is clicked:  
- If the **clicked cell was 1**: Toggle it to 0 and toggle its **left neighbor** (if in bounds).  
- If the **clicked cell was 0**: Toggle it to 1. No neighbors are affected.  

**Application**:  
- Click a **g3** cell.  
  - If the cell was 1: Flip it and its left neighbor.  
  - If the cell was 0: Flip only the cell.  

---

## Glyph g2  
**Evidence**:  
No clicks on **g2** cells (A, F, H) were recorded in the trajectory.  

**Rule**:  
**Undetermined**. The rules for **g2** cannot be inferred from the provided data.  

**Application**:  
- No applicable rules derived from the observed trajectory.  

---

### Notes  
- Rules for **g1** and **g3** are supported by the observed transitions.  
- **g2** rules remain unresolved due to lack of data.  
- Boundary checks: Neighbor toggles are clipped at board edges (e.g., no left neighbor for column 1).  
- Rules apply **simultaneously** using original values; chained clicks are not triggered.
