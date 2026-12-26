---
name: state-prediction-p04-h09
description: |
  Skill for Instance P04
---

# Skill for Instance P04

## Glyph g1
**Rule:** When a cell with glyph `g1` is clicked:
- If the cell was **0** before the click, **flip the clicked cell only**.
- **No evidence** for when the cell was **1** (untested).

**Evidence:**
- **Trajectory H09, Step 1:** Clicking `I` (g1, 0) flipped `I` from 0→1.
- **Trajectory H09, Step 4:** Clicking `G` (g1, 0) flipped `G` from 0→1.

**Application:** Clicking a `g1` cell with value **0** toggles it to **1**. If the cell was **1**, the rule is **unknown** (not observed).

---

## Glyph g2
**Rule:** When a cell with glyph `g2` is clicked:
- If the cell was **1** before the click, **flip the clicked cell and its right neighbor**.
- **No evidence** for when the cell was **0** (untested).

**Evidence:**
- **Trajectory H09, Step 2:** Clicking `F` (g2, 1) flipped `F` from 1→0 (no right neighbor, so only `F` changed).
- **Trajectory H09, Step 5:** Clicking `B` (g2, 1) flipped `B` and its right neighbor `C` from 1→0.

**Application:** Clicking a `g2` cell with value **1** toggles it and its **right neighbor**. If the cell was **0**, the rule is **unknown** (not observed).

---

## Glyph g3
**Rule:** When a cell with glyph `g3` is clicked:
- If the cell was **0** before the click, **flip the clicked cell and its left neighbor**.
- If the cell was **1** before the click, **flip the clicked cell only**.

**Evidence:**
- **Trajectory H09, Step 3:** Clicking `C` (g3, 0) flipped `C` and its left neighbor `B` from 0→1.
- **Trajectory H09, Step 6:** Clicking `A` (g3, 1) flipped `A` from 1→0 (no left neighbor, so only `A` changed).

**Application:** Clicking a `g3` cell:
- Toggles the **clicked cell** and its **left neighbor** if the cell was **0**.
- Toggles the **clicked cell only** if the cell was **1**.
