---
name: state-prediction-p10-h05
description: |
  Skill for Instance P10: Glyph Transition Rules with Toggle Reuse
---

# Skill for Instance P10: Glyph Transition Rules with Toggle Reuse

## Glyph g1
**Rule**: Clicking a `g1` cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Supporting Evidence**:  
- **Step 1**: Clicking `D` (g1, 1) → toggled to 0 (from `111101000` → `111001000`).  
- **Step 2**: Clicking `B` (g1, 1) → toggled to 0 (from `111001000` → `001001000`).  
- **Step 8**: Clicking `H` (g1, 0) → toggled to 1 (from `011010000` → `011010010`).  

**Application**:  
[reuse skill: toggle-cell-value | when: clicking any g1 cell | provides: toggle self value]  
No other cells change.  

---

## Glyph g2
**Rule**: Clicking a `g2` cell toggles its value (0 ↔ 1). No neighboring cells are affected.  
**Supporting Evidence**:  
- **Step 4**: Clicking `F` (g2, 1) → toggled to 0 (from `001001000` → `001000000`).  
- **Step 7**: Clicking `E` (g2, 0) → toggled to 1 (from `000000000` → `000010000`).  

**Application**:  
[reuse skill: toggle-cell-value | when: clicking any g2 cell | provides: toggle self value]  
No other cells change.  

---

## Glyph g3
**Rule**:  
- If the clicked `g3` cell is **1**, toggle it to **0**. No other cells change.  
- If the clicked `g3` cell is **0**, toggle it to **1** **and** toggle the cell to its **left** (if it exists).  

**Supporting Evidence**:  
- **Step 3**: Clicking `A` (g3, 1) → toggled to 0 (from `111001000` → `011001000`).  
- **Step 5**: Clicking `C` (g3, 1) → toggled to 0 (from `001000000` → `000000000`).  
- **Step 6**: Clicking `C` (g3, 0) → toggled to 1 and toggled `B` (from `000000000` → `011000000`).  

**Application**:  
1. [reuse skill: toggle-cell-value | when: clicking g3 cell with value 1 | provides: toggle self value]  
2. If the cell is 0:  
   a. [reuse skill: toggle-cell-value | when: clicking g3 cell with value 0 | provides: toggle self value]  
   b. Toggle the cell immediately to the left (if within bounds).  

---

## Unresolved Cases  
- **g3**: Only one example of a 0-click (on `C`). No evidence of clicking a `g3` cell in column 1 (e.g., `A`) when it is 0.  
- **g1/g2**: No evidence of chained effects (e.g., clicking a 0 toggling neighbors). Rules inferred from single-cell changes.  

**Note**: Rules apply to the original board state before the click. Changes are applied simultaneously and do not trigger further clicks.
