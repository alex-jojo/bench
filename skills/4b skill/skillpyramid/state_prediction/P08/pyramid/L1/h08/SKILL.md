---
name: state-prediction-p08-h08
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3

**Rules for g1, g2, and g3:**
- **Clicking a cell with glyph X (g1/g2/g3) flips its value (0 → 1 or 1 → 0).**
- **No neighbors are affected** by the click. The clicked cell's value is updated independently of its neighbors.

---

### **Supporting Evidence**

1. **g1 (E, A, H):**
   - **Clicking E (0 → 1):** In step 3, E (g1) changes from 0 to 1. No neighbors (D=1, F=1, B=1, G=0) change.
   - **Clicking A (1 → 0):** In step 6, A (g1) changes from 1 to 0. No neighbors (B=1, C=1) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

2. **g2 (C, G):**
   - **Clicking C (0 → 1):** In step 1, C (g2) changes from 0 to 1. No neighbors (B=1, D=0) change.
   - **Clicking G (0 → 1):** In step 5, G (g2) changes from 0 to 1. No neighbors (F=1, H=1) change.

3. **g3 (F, H):**
   - **Clicking F (0 → 1):** In step 2, F (g3) changes from 0 to 1. No neighbors (E=0, G=0) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

---

### **Application Procedure**

1. **Identify the glyph of the clicked cell** (g1/g2/g3).
2. **Check the cell's current value** (0 or 1).
3. [reuse skill: cell-flip-atomic | when: clicking a cell with glyph g1, g2, or g3 | provides: flips the clicked cell's value (0↔1) without modifying neighbors]
4. **No neighboring cells are updated** during the transition.
5. **Repeat** for all clicks in the sequence, using the original board state for calculations.

---

### **Unresolved Cases**

- The problem states that **same glyphs may affect neighbors differently** based on the clicked cell's value, but **no neighbor changes** were observed in any of the trajectories. This suggests that the rules for all glyphs are **identical** (flip the clicked cell only), or that the neighbor_table entries for all glyphs are **00, 01, 10, 11 → 0, 0, 0, 0**, meaning no changes to neighbors. This remains unconfirmed due to limited data.
