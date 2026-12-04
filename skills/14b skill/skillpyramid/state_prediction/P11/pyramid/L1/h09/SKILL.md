---
name: state-prediction-p11-h09
description: |
  Provisional Skill for Instance P11
---

# Provisional Skill for Instance P11

## Glyph g1
**Observations:**
- Clicking **B** (g1) when it was **1** (state "011101001" → "001101000") toggled it to **0**.
- Clicking **G** (g1) when it was **0** (state "001101000" → "001101100") toggled it to **1**.
- Clicking **B** again (g1) when it was **0** (state "001111110" → "011111110") toggled it to **1**.

**Rule:**  
[reuse skill: cell-toggle | when: clicking any glyph (g1, g2, g3) | provides: toggle the clicked cell's value (0 ↔ 1)]

**Application:**  
Delegates to the shared atomic operation for toggling any cell's value.

---

## Glyph g2
**Observations:**
- Clicking **E** (g2) when it was **0** (state "001101100" → "001111100") toggled it to **1**.

**Rule:**  
[reuse skill: cell-toggle | when: clicking any glyph (g1, g2, g3) | provides: toggle the clicked cell's value (0 ↔ 1)]

**Application:**  
Delegates to the shared atomic operation for toggling any cell's value.

---

## Glyph g3
**Observations:**
- Clicking **I** (g3) when it was **1** (state "011101001" → "011101000") toggled it to **0**.
- Clicking **H** (g3) when it was **0** (state "001111100" → "001111110") toggled it to **1**.

**Rule:**  
[reuse skill: cell-toggle | when: clicking any glyph (g1, g2, g3) | provides: toggle the clicked cell's value (0 ↔ 1)]

**Application:**  
Delegates to the shared atomic operation for toggling any cell's value.

---

## Unresolved Cases
- **No evidence of neighbor effects:** The observed transitions for all glyphs only involve the clicked cell. The problem statement notes that same-glyph rules may differ based on the cell's state (0/1), but this was not observed in the trajectory.
- **Lack of repeated tests:** For example, **g2** was only clicked once (when it was 0). A click on **g2** when it was 1 would be needed to confirm the rule fully.

## Summary
All glyphs (g1, g2, g3) follow the same rule: **clicking toggles the cell's value (0 ↔ 1)**. This behavior is now encapsulated in the shared atomic skill `cell-toggle`, which applies to all glyphs and ensures no neighbor effects occur. The original observations remain consistent with this unified operation.
