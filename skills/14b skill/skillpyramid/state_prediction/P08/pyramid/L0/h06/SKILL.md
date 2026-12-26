---
name: state-prediction-p08-h06
description: |
  Transition Rules for Glyphs in Instance P08
---

# Transition Rules for Glyphs in Instance P08

## **g1**
- **Observed Behavior**: When a g1 cell is clicked and its value is **1**, it **flips itself** and its **down neighbor** (if within bounds). 
- **Supporting Evidence**: 
  - **Step 3** (clicking E, value 1): E flipped from 1→0, and H (down neighbor) flipped from 0→1.
  - **Step 2** (clicking I, value 1): I flipped from 1→0 (no down neighbor exists, so only self-flip).
- **Uncertainty**: No data on g1 clicked when value is 0. Rules for 0 are untested.

---

## **g2**
- **Observed Behavior**: Clicking a g2 cell always **flips itself**, regardless of its current value (0 or 1). No neighbors are affected.
- **Supporting Evidence**: 
  - **Step 1** (clicking G, value 0): G flipped from 0→1.
  - **Step 5** (clicking G, value 1): G flipped from 1→0.
- **Uncertainty**: No neighbor interactions observed. Rules apply only to self-flip.

---

## **g3**
- **Observed Behavior**: When a g3 cell is clicked and its value is **1**, it **flips itself**. 
- **Supporting Evidence**: 
  - **Step 4** (clicking A, value 1): A flipped from 1→0.
- **Uncertainty**: No data on g3 clicked when value is 0. Rules for 0 are untested.

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's value** before the click.
3. **Apply the rule**:
   - **g1**: If value is 1, flip the cell and its down neighbor (if within bounds).
   - **g2**: Always flip the cell itself.
   - **g3**: If value is 1, flip the cell itself.
4. **Clip changes** at board boundaries (no effect beyond edges). Updates occur **simultaneously** using the original board state.
