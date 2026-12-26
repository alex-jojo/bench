---
name: state-prediction-p06-h07
description: |
  State-Transition Rules for Instance P06
---

# State-Transition Rules for Instance P06

## Glyph g1
**Evidence from Trajectory H07:**
- **Click E (g1, value 0):** Flipped E (0→1), F (1→0), and H (1→0). Neighbors: right (F) and down (H) of E.
- **Click G (g1, value 0):** Flipped G (0→1) and H (0→1). Neighbors: right (H) of G.
- **Click I (g1, value 0):** Flipped I (0→1). No neighbors (edge of board).

**Rule:** When a `g1` cell is clicked and its value is **0**, it **flips itself** and its **right** and **down** neighbors (if within bounds).  
**Uncertainty:** No data exists for `g1` when clicked as **1**.

---

## Glyph g2
**Evidence from Trajectory H07:**
- **Click C (g2, value 1):** Flipped C (1→0) and B (1→0). Neighbor: left (B) of C.

**Rule:** When a `g2` cell is clicked and its value is **1**, it **flips itself** and its **left** neighbor.  
**Uncertainty:** No data exists for `g2` when clicked as **0**.

---

## Glyph g3
**Observations:** No clicks on any `g3` cells in the recorded trajectory (buttons B, D, F).  
**Conclusion:** **Insufficient data** to infer rules for `g3`. All transitions involving `g3` remain **untested**.

---

## Application Procedure
- **For `g1` (when value is 0):** Flip the clicked cell and its **right** and **down** neighbors (if they exist).  
- **For `g2` (when value is 1):** Flip the clicked cell and its **left** neighbor.  
- **For `g3`:** No applicable rules derived from the given data.  

**Note:** Rules apply **simultaneously** using the **original board state**, with boundary clipping. Do not trigger chained clicks.
