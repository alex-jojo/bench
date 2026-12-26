---
name: state-prediction-p03-h02
description: |
  Provisional Skill for Instance P03
---

### Provisional Skill for Instance P03

#### **g1 (Glyph g1)**
- **Evidence**: Clicking g1 (buttons B, I) toggles the clicked cell (0→1 or 1→0) **without affecting neighboring cells**.
  - Example: Step 2 (click B: 0→1), Step 3 (click I: 0→1), Step 6 (click B: 0→1), Step 7 (click I: 1→0).
- **Rule**: Clicking a g1 button toggles its own state (0↔1). No other cells are affected.
- **Uncertainty**: No evidence of neighbor interaction for g1. All observed changes were isolated.

#### **g3 (Glyph g3)**
- **Evidence**: Clicking g3 (buttons G, D) toggles the clicked cell (0→1 or 1→0) **without affecting neighboring cells**.
  - Example: Step 1 (click G: 0→1), Step 5 (click D: 1→0).
- **Rule**: Clicking a g3 button toggles its own state (0↔1). No other cells are affected.
- **Uncertainty**: No evidence of neighbor interaction for g3. All observed changes were isolated.

#### **g2 (Glyph g2)**
- **Evidence**: Only one observed click (Step 4, button C) where g2 was 1. Clicking toggled C (1→0), B (1→0), and E (1→0). 
  - **Unusual pattern**: Neighboring cells B (left) and E (diagonally down-left) changed, but F (directly below C) did not.
- **Rule**: **Provisional**: Clicking a g2 button when it is 1 toggles itself and **two adjacent cells** (e.g., left and diagonally down-left). However, this is **not confirmed** due to limited data.
- **Uncertainty**: Only one example exists. No evidence of g2 behavior when clicked as 0 or in other configurations.

---

### **Application Procedure**
- **For g1 or g3**: Clicking any button with g1 or g3 toggles its own state (0↔1). No other cells are affected.
- **For g2**: If a g2 button is clicked:
  - If it is **1**, toggle itself and **two adjacent cells** (e.g., left and diagonally down-left, as observed in Step 4).
  - If it is **0**, behavior is **untested** (no evidence in this trajectory).

### **Unresolved Cases**
- **g2**: Rules for clicking g2 when it is 0 or in different positions are **not tested** in this trajectory. The observed change in Step 4 may not generalize. Alternative explanations (e.g., toggling only the clicked cell) cannot be ruled out without further data.
