---
name: state-prediction-p03-h08
description: |
  Provisional Skill for Instance P03
---

# Provisional Skill for Instance P03

## Glyph g1 Transition Rule
**Observations:**
- Clicking **B (g1)** when it was **0** toggled only itself to **1** (Trajectory H08, Step 2).
- Clicking **B (g1)** again when it was **1** toggled itself to **0**, the right neighbor **C**, and the cell below **E** (Trajectory H08, Step 3).
- Clicking **H (g1)** when it was **0** toggled only itself to **1** (Trajectory H08, Step 5).

**Rule:**
When a **g1** cell is clicked:
- If its current value is **0**, toggle it to **1**.
- If its current value is **1**, toggle it to **0**, and also toggle the cell to the **right** (if within bounds) and the cell **below** (if within bounds).

**Application:**
- For a click on cell **(row, column)** with value **1**, toggle itself, the cell at **(row, column+1)**, and **(row+1, column)**.
- Clip changes at board boundaries (e.g., no right neighbor for column 3, no below neighbor for row 3).

---

## Glyph g3 Transition Rule
**Observations:**
- Clicking **E (g3)** when it was **1** toggled only itself to **0** (Trajectory H08, Step 1 and Step 4).

**Rule:**
When a **g3** cell is clicked:
- Toggle its value (from **0** to **1** or **1** to **0**).
- No other cells are affected (based on observed data).

**Application:**
- Toggle the clicked **g3** cell's value directly, without affecting neighbors.

**Uncertainty:**
- Only one observed case (value **1** → **0**). No data on **g3** cells with value **0** or their neighbor effects.

---

## Glyph g2 Transition Rule
**Observations:**
- No clicks on **g2** cells (A, C, F) in the provided trajectory.

**Rule:**
- **No evidence** to infer a transition rule for **g2** in this instance.

**Application:**
- Cannot determine behavior for **g2** cells from this trajectory. Further data required.

---

## Summary of Applicability
- **g1**: Fully supported by observed transitions. Apply toggling based on value and neighbors.
- **g3**: Partially supported (only value toggle observed). Assume no neighbor effects unless contradicted.
- **g2**: No evidence. Cannot apply rules.
