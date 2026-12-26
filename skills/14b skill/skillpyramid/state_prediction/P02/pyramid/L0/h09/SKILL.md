---
name: state-prediction-p02-h09
description: |
  Skill for Instance P02
---

### Skill for Instance P02

#### Glyph g1
**Observations:**
- Clicking H (g1) when it was 0 flipped it to 1. No other cells changed.

**Rule:**
- Clicking a g1 cell toggles its own value (0→1 or 1→0). No neighbors are affected based on the single observed case. This rule is inferred from the one example, but further data would be needed to confirm if neighbors are ever involved.

**Application:**
- If a g1 cell is clicked, its value flips. Neighbors remain unchanged.

#### Glyph g2
**Observations:**
- Clicking E (g2) when it was 1 flipped it to 0. No other cells changed.

**Rule:**
- Clicking a g2 cell toggles its own value (0→1 or 1→0). No neighbors are affected based on the single observed case. This rule is inferred from the one example, but further data would be needed to confirm if neighbors are ever involved.

**Application:**
- If a g2 cell is clicked, its value flips. Neighbors remain unchanged.

#### Glyph g3
**Observations:**
- Clicking B (g3) when it was 0 flipped it to 1. No other cells changed.
- Clicking B (g3) when it was 1 flipped it to 0 and its right neighbor (C) from 0 to 1.
- Clicking G (g3) when it was 1 flipped it to 0 and its right neighbor (H) from 1 to 0.

**Rule:**
- If a g3 cell is clicked:
  - **When its value is 0:** Toggle only the clicked cell.
  - **When its value is 1:** Toggle the clicked cell and its right neighbor (if within bounds).

**Application:**
- For a g3 cell:
  1. Check its current value.
  2. If 0: Flip only the cell.
  3. If 1: Flip the cell and its right neighbor (if it exists).

---

**Unresolved Cases:**
- For g1 and g2, the rules are inferred from a single example each. Additional data would be needed to confirm if their behavior changes when clicked on 1 or if neighbors are ever affected.
- The boundary behavior for g3's right neighbor (e.g., clicking I, which has no right neighbor) is not tested in this trajectory.
