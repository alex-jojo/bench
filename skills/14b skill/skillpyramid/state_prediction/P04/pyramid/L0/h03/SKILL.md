---
name: state-prediction-p04-h03
description: |
  Skill: Transition Rules for Glyphs in Instance P04
---

### Skill: Transition Rules for Glyphs in Instance P04

#### **Glyph g1**
**Observed Behavior:**
- When clicked on a **0**, the **clicked cell flips to 1**, and **no neighbors are affected**.
  - **Evidence**: Steps 4 (click D), 6 (click I), and 7 (click G) all involved clicking g1 buttons on 0, resulting in only the clicked cell flipping.
- **Unresolved Case**: Clicking a **1** (not observed in the trajectory). No data to infer behavior for this scenario.

**Application Procedure**:
- Clicking any g1 cell (D, G, I) on a **0** flips only the cell itself. Do not assume behavior for 1s unless further evidence is available.

---

#### **Glyph g2**
**Observed Behavior:**
- When clicked on a **1**, the **clicked cell flips to 0**, and the **right neighbor flips** (if it exists).
  - **Evidence**: Step 2 (click B): B was 1, flipped to 0, and right neighbor C (0 → 1).
- When clicked on a **0**, the **clicked cell flips to 1**, and **no neighbors are affected**.
  - **Evidence**: Step 3 (click F): F was 0, flipped to 1; no other changes.

**Application Procedure**:
- Clicking a g2 cell (B, F, H) on a **1** flips the cell and its **right neighbor** (if within bounds). Clicking on a **0** flips only the cell itself.

---

#### **Glyph g3**
**Observed Behavior:**
- When clicked on a **1**, the **clicked cell flips to 0**, and **no neighbors are affected**.
  - **Evidence**: Step 1 (click E): E was 1, flipped to 0; no other changes.
- When clicked on a **0**, the **clicked cell flips to 1**, and the **left neighbor flips** (if it exists).
  - **Evidence**: Step 5 (click E): E was 0, flipped to 1; left neighbor D (1 → 0).

**Application Procedure**:
- Clicking a g3 cell (A, C, E) on a **1** flips only the cell. On a **0**, flips the cell and its **left neighbor** (if within bounds).

---

### Notes on Uncertainty
- **g1**: No evidence exists for clicking a 1. Rules for this case are **unresolved**.
- **Boundary Handling**: Neighbor updates are clipped at board edges (e.g., leftmost cells have no left neighbor, rightmost have no right neighbor).
- **Independence**: Rules apply regardless of the goal or remaining clicks.
