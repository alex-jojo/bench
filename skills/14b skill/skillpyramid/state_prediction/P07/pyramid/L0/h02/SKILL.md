---
name: state-prediction-p07-h02
description: |
  Skill for Instance P07
---

# Skill for Instance P07

## Glyph g1 (Buttons C, G, I)
**Observations:**
- Clicking G (g1) when it was **0** flipped it to **1** (Step 4 of trajectory H02). No other cells changed.
- No other clicks on g1 buttons (C, I) in the trajectory.

**Inferred Rule:**
- When a **g1** cell is **0** and clicked, it **flips to 1**. 
- When a **g1** cell is **1** and clicked, the effect is **unknown** (no evidence in this trajectory).

**Application:**
- Click a **g1** cell. If it is **0**, flip it to **1**. If it is **1**, no changes are observed in this data, so the effect remains uncertain.

---

## Glyph g2 (Buttons A, F, H)
**Observations:**
- Clicking A (g2) when it was **1** flipped it to **0** (Step 1 of H02).
- Clicking H (g2) when it was **0** flipped it to **1** (Step 2 of H02).
- Clicking A (g2) again when it was **0** flipped it to **1** (Step 3 of H02).
- Clicking H (g2) when it was **1** flipped it to **0** (Step 5 of H02).

**Inferred Rule:**
- When a **g2** cell is clicked, it **flips its value** (0 → 1 or 1 → 0).
- **No neighbor cells are affected** in any observed case.

**Application:**
- Click a **g2** cell. It always flips its value. No changes to neighboring cells.

---

## Glyph g3 (Buttons B, D, E)
**Observations:**
- Buttons B (g3), D (g3), and E (g3) were **never clicked** in trajectory H02.
- Their initial values were **0, 0, 1** respectively, and remained unchanged throughout the trajectory.

**Inferred Rule:**
- **No data** is available to determine the behavior of **g3** in this trajectory. The rules for g3 are **unknown** based on the provided evidence.

**Application:**
- No conclusions can be drawn for **g3** from this trajectory. Further observations are required.

---

## Summary
- **g1**: Flips 0→1 on click; 1→? (unknown).
- **g2**: Always flips the clicked cell (0→1 or 1→0), no neighbor effects.
- **g3**: No evidence; rules undetermined.
