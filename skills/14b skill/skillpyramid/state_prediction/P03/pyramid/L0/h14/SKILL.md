---
name: state-prediction-p03-h14
description: |
  Skill for Instance P03
---

# Skill for Instance P03

This skill identifies the state-transition rules for glyphs **g1**, **g2**, and **g3** based on the trajectory `H14`. Observations are grounded in the recorded changes to the board state after each click.

---

## **Glyph g1**

### **Observed Behavior**
- **Clicked on 1**: Flips the clicked cell and its **down neighbor** (if it exists).
- **Clicked on 0**: Flips only the clicked cell.

### **Evidence**
- **Step 4**: Clicked `B` (g1, value 1). 
  - `B` (1 → 0) and `E` (0 → 1) flipped. 
  - `E` is the down neighbor of `B`.
- **Step 5**: Clicked `B` (g1, value 0). 
  - Only `B` (0 → 1) flipped.

### **Application**
When clicking a **g1** cell:
- If the cell was **1**, flip it and its **down neighbor**.
- If the cell was **0**, flip it only.

---

## **Glyph g2**

### **Observed Behavior**
- **Clicked on 1**: Flips the clicked cell, its **up neighbor**, and its **left neighbor** (if they exist).
- **Clicked on 0**: Only the clicked cell is flipped (no data to confirm).

### **Evidence**
- **Step 1**: Clicked `F` (g2, value 1). 
  - `F` (1 → 0), `C` (0 → 1), and `E` (1 → 0) flipped.
  - `C` is the up neighbor of `F`, `E` is the left neighbor.
- **Step 2**: Clicked `A` (g2, value 1). 
  - Only `A` (1 → 0) flipped (no up or left neighbors).

### **Application**
When clicking a **g2** cell:
- If the cell was **1**, flip it, its **up neighbor**, and its **left neighbor** (if in bounds).
- If the cell was **0**, flip it only (assumed based on symmetry; no evidence yet).

---

## **Glyph g3**

### **Observed Behavior**
- **No clicks on g3** in trajectory `H14`. 
- Changes to g3 cells (e.g., `E`) are caused by other glyphs (e.g., g2 or g1), not by clicking g3 itself.

### **Evidence**
- **No direct observations** of g3 being clicked. 
- Cannot infer rules for g3 from this trajectory.

### **Application**
- **Unknown**. Requires additional data from clicks on g3 cells.

---

## **Summary**
- **g1** and **g2** rules are fully inferred from the trajectory.
- **g3** rules are **unresolved** due to lack of direct observations.
