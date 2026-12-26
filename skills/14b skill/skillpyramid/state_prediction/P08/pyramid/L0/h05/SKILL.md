---
name: state-prediction-p08-h05
description: |
  Skill for Instance P08
---

# Skill for Instance P08

## Glyph g1
**Observations:**
- Clicking button I (g1) when it was `1` flipped it to `0` (Trajectory H05, step 2).
- Clicking button I (g1) when it was `0` flipped it to `1` (Trajectory H05, step 4).

**Rule:**
When a `g1` button is clicked, the **clicked cell flips** (0→1 or 1→0). No neighboring cells are affected. This is consistent across observed transitions for g1.

**Application:**
Clicking any `g1` button toggles its own value, regardless of its initial state. Neighboring cells remain unchanged.

---

## Glyph g2
**Observations:**
- Clicking button C (g2) when it was `0` flipped it to `1` (Trajectory H05, step 1).
- Clicking button G (g2) when it was `1` flipped it to `0` (Trajectory H05, step 3).
- Clicking button C (g2) when it was `1` flipped it to `0` (Trajectory H05, step 5).

**Rule:**
When a `g2` button is clicked, the **clicked cell flips** (0→1 or 1→0). No neighboring cells are affected. This is consistent across observed transitions for g2.

**Application:**
Clicking any `g2` button toggles its own value, regardless of its initial state. Neighboring cells remain unchanged.

---

## Glyph g3
**Observations:**
- No `g3` buttons were clicked in the provided trajectory. Buttons A, F, and H are `g3`, but they were never clicked.

**Rule:**
Insufficient data to determine the transition rule for `g3`. The observed trajectory does not include any clicks on `g3` buttons, so their behavior cannot be inferred from this evidence.

**Application:**
The effect of clicking a `g3` button is unknown based on the provided data. Further observations involving `g3` are required to determine its rule.

---

### Summary
- **g1** and **g2** buttons toggle their own value when clicked, with no effect on neighbors.
- **g3** behavior is **undetermined** from this trajectory.
