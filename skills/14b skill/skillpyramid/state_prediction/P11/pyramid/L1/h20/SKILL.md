---
name: state-prediction-p11-h20
description: |
  Skill for Instance P11
---

# Skill for Instance P11

## Glyph g1
**Rule:** When a `g1` cell is clicked and its value is **0**, it triggers a self-toggle via [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: flip cell value] and also affects its **down neighbor** (if the neighbor exists). If the clicked cell is **1**, the behavior is **unobserved** in this trajectory.

**Evidence:**
- **Step 1:** Clicked `F` (g1, 0) → [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: flip cell value] executed, and down neighbor `I` flipped from 0 to 1.
- **Step 3:** Clicked `G` (g1, 0) → [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: flip cell value] executed. No down neighbor exists, so only the clicked cell changed.

**Application:** Identify the clicked `g1` cell. If its value is 0, execute [reuse skill: cell-toggle-self | when: clicked cell is 0 | provides: flip cell value] and flip the down neighbor (if within bounds). If its value is 1, the effect is **unknown** based on this trajectory.

---

## Glyph g2
**Rule:** When a `g2` cell is clicked, it triggers a self-toggle via [reuse skill: cell-toggle-self | when: any click | provides: flip cell value]. Neighbor behavior is **unobserved** in this trajectory.

**Evidence:**
- **Step 6:** Clicked `E` (g2, 0) → [reuse skill: cell-toggle-self | when: any click | provides: flip cell value] executed, flipping `E` to 1. No other cells changed.

**Application:** Clicking any `g2` cell executes [reuse skill: cell-toggle-self | when: any click | provides: flip cell value]. Neighbor behavior is **not determined** by this trajectory.

---

## Glyph g3
**Rule:** When a `g3` cell is clicked, it triggers a self-toggle via [reuse skill: cell-toggle-self | when: any click | provides: flip cell value]. No neighbors are affected.

**Evidence:**
- **Step 2:** Clicked `H` (g3, 1) → [reuse skill: cell-toggle-self | when: any click | provides: flip cell value] executed, flipping `H` to 0.
- **Step 4:** Clicked `H` (g3, 0) → [reuse skill: cell-toggle-self | when: any click | provides: flip cell value] executed, flipping `H` to 1.
- **Step 5:** Clicked `A` (g3, 0) → [reuse skill: cell-toggle-self | when: any click | provides: flip cell value] executed, flipping `A` to 1.
- **Step 7:** Clicked `A` (g3, 1) → [reuse skill: cell-toggle-self | when: any click | provides: flip cell value] executed, flipping `A` to 0.

**Application:** Clicking any `g3` cell executes [reuse skill: cell-toggle-self | when: any click | provides: flip cell value]. No neighbors are modified.

---

## Notes on Uncertainty
- **g1** and **g2** rules are based on **single or limited observations**. For `g1`, the effect of clicking a `1` is **unobserved**. For `g2`, neighbor behavior is **not tested**.
- **g3** rules are **well-supported** by multiple observations across different values (0 and 1).
