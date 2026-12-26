---
name: state-prediction-p02-h04
description: |
  Skill: State Transition Rules for Glyphs in Instance P02
---

# Skill: State Transition Rules for Glyphs in Instance P02

## Glyph g1  
**Rule**: Clicking a `g1` cell toggles its value (0→1 or 1→0). If the original value was `1`, the cell below (if in bounds) is also toggled.  
**Evidence**:  
- Trajectory H04: Clicking **A** (g1) when it was `0` (initial state `010000111`) changed it to `1` (state `110000111`). No other cells changed.  
**Application**:  
- When a `g1` cell is `0`, clicking it toggles it to `1` with no neighbor effects.  
- When a `g1` cell is `1`, clicking it toggles it to `0` and toggles the cell below (if in bounds).  
- [reuse skill: glyph-state-conditional-toggle | when: glyph-specific rules | provides: conditional neighbor effects]  

---

## Glyph g2  
**Rule**: Clicking a `g2` cell toggles its value (0→1 or 1→0). No other cells are affected.  
**Evidence**:  
- Trajectory H04:  
  - Clicking **E** (g2) when it was `0` (state `110000111`) changed it to `1` (state `110010111`).  
  - Clicking **C** (g2) when it was `0` (state `110010001`) changed it to `1` (state `111010001`).  
**Application**:  
- When a `g2` cell is `0` or `1`, clicking it toggles it to the opposite value with no neighbor effects.  
- [reuse skill: glyph-state-conditional-toggle | when: glyph-specific rules | provides: conditional neighbor effects]  

---

## Glyph g3  
**Rule**: Clicking a `g3` cell toggles its value (0→1 or 1→0). If the original value was `1`, the cell to the right (if in bounds) is also toggled.  
**Evidence**:  
- Trajectory H04: Clicking **G** (g3) when it was `1` (state `110010111`) flipped it to `0` and toggled **H** (right neighbor) from `1` to `0` (state `110010001`).  
**Application**:  
- When a `g3` cell is `0`, clicking it toggles it to `1` with no neighbor effects.  
- When a `g3` cell is `1`, clicking it toggles it to `0` and toggles the cell to the right (if in bounds).  
- [reuse skill: glyph-state-conditional-toggle | when: glyph-specific rules | provides: conditional neighbor effects]  

---

## Unresolved Cases  
- **g3 on `0`**: No observed examples of clicking a `g3` cell with value `0`.  
- **g1/g2 on `1`**: No observed examples of clicking `g1` or `g2` cells with value `1`.  
- **g3 on leftmost column**: Clicking a `g3` cell in column 1 (e.g., **G**) with value `1` toggles the right neighbor. If the cell is in column 3 (e.g., **I**), the right neighbor is out of bounds and unaffected.  

**Note**: Rules apply to the original board state before the click. Changes are applied simultaneously.
