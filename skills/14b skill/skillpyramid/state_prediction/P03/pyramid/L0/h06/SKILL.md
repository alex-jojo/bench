---
name: state-prediction-p03-h06
description: |
  Skill for Instance P03
---

# Skill for Instance P03

## Glyph g1
**Rule:** Clicking a **g1** cell toggles its own state (0 ↔ 1) regardless of its value before the click.  
**Evidence:**  
- Step 3: Clicking **I** (g1, value 0) → toggled to 1.  
- Step 6: Clicking **I** (g1, value 1) → toggled to 0.  
**Application:** When a **g1** cell is clicked, its value flips. No neighboring cells are affected.  
**Unresolved Cases:** No data on clicks where **g1** cells are adjacent to boundary cells, but the rule is consistent with observed behavior.

---

## Glyph g2
**Rule:**  
- If the clicked **g2** cell is **1**, toggle **itself**, **left neighbor**, and **up neighbor** (if they exist).  
- If the clicked **g2** cell is **0**, toggle **itself** and **left neighbor** (if it exists).  
**Evidence:**  
- Step 1: Clicking **F** (g2, 1) → toggled **F**, **E** (left), and **C** (up).  
- Step 4: Clicking **A** (g2, 0) → toggled **A** only (no left neighbor).  
- Step 5: Clicking **F** (g2, 0) → toggled **F** and **E** (left).  
**Application:**  
1. Check the clicked **g2** cell’s value before the click.  
2. If **1**, toggle itself, left, and up.  
3. If **0**, toggle itself and left.  
**Unresolved Cases:**  
- No data on **g2** cells at the top row (e.g., **A** or **D**) when clicked as **1** (would they toggle down instead of up?).  
- No data on **g2** cells with no left neighbor (e.g., **D**, **G**) when clicked as **0** (would they toggle only themselves?).

---

## Glyph g3
**Rule:** Clicking a **g3** cell toggles its own state (0 ↔ 1) regardless of its value before the click.  
**Evidence:**  
- Step 2: Clicking **E** (g3, 1) → toggled to 0.  
**Application:** When a **g3** cell is clicked, its value flips. No neighboring cells are affected.  
**Unresolved Cases:** Only one example observed; no data on **g3** cells at boundaries or with different values. The rule is tentative but consistent with the single example.

---

## Summary
- **g1** and **g3** follow simple self-toggle rules.  
- **g2** behavior depends on the clicked cell’s value and position (left/up neighbors).  
- **g2** rules are supported by multiple examples, but edge cases (e.g., top row, no left neighbor) remain untested.  
- Apply rules **simultaneously** using the **original board state** before any clicks.
