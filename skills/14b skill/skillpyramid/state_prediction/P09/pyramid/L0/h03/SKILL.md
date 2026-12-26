---
name: state-prediction-p09-h03
description: |
  Skill for Instance P09
---

# Skill for Instance P09

## Glyph g1 (buttons D, E, I)
**Observations:**
- Clicking g1 when value=1 (e.g., step 2: button D) flips:
  - **Self** (1→0)
  - **Right neighbor** (E: 1→0)
  - **Down neighbor** (G: 1→0)
- Clicking g1 when value=0 (e.g., step 3: button I) flips:
  - **Self** (0→1)
  - No other cells change.

**Rule:**
- If clicked on **1**, flip **self**, **right**, and **down** neighbors (1→0).
- If clicked on **0**, flip **self** (0→1).
- **Neighbor Table** for g1:
  - (1,1) → 0
  - (0,0) → 1
  - Other combinations (e.g., (1,0)) are not observed.

**Application:**  
When a g1 cell is clicked, check its value. If 1, flip self, right, and down neighbors. If 0, flip self only.

---

## Glyph g2 (buttons A, C, F)
**Observations:**
- Clicking g2 when value=1 (e.g., step 1: button F) flips:
  - **Self** (1→0)
  - **Up neighbor** (C: 0→1)
  - **Left neighbor** (E: 0→1)
- Clicking g2 when value=0 (e.g., step 4: button A) flips:
  - **Self** (0→1)
  - No other cells change.

**Rule:**
- If clicked on **1**, flip **self**, **up**, and **left** neighbors (1→0).
- If clicked on **0**, flip **self** (0→1).
- **Neighbor Table** for g2:
  - (1,0) → 1
  - (0,0) → 1
  - Other combinations (e.g., (1,1)) are not observed.

**Application:**  
When a g2 cell is clicked, check its value. If 1, flip self, up, and left neighbors. If 0, flip self only.

---

## Glyph g3 (buttons B, G, H)
**Observations:**
- Clicking g3 when value=0 (e.g., step 5: button B) flips:
  - **Self** (0→1)
  - No other cells change.
- No data exists for g3 when clicked on **1**.

**Rule:**
- If clicked on **0**, flip **self** (0→1).
- **When clicked on 1**, the effect is **unknown** based on the given trajectory.

**Application:**  
When a g3 cell is clicked, check its value. If 0, flip self. If 1, the effect is not determined by the provided data.

---

## Summary
- **g1** and **g2** have clear rules for both 0 and 1 clicks.
- **g3** only has a confirmed rule for 0-clicks; 1-click behavior is unresolved.
- All rules apply **simultaneously** using the original board state, **clipping at boundaries** (e.g., no neighbors beyond the grid).
