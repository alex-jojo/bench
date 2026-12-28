---
name: state-prediction-p06-h16
description: |
  Skill Output
---

### Skill Output

**Skill: State-Transition Rules for Glyphs g1, g2, and g3**

#### **Glyph g1**
- **Rule:** When the clicked cell is **1**, the neighbor becomes **1** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to all neighbors of the clicked cell (up, down, left, right) when the clicked cell is **1**.
- **Evidence:**
  - **Step 2 (click E):** Clicked cell E (1) → neighbors B (1), D (1), H (0), F (0) → B, D remain 1; H, F become 1.
  - **Step 4 (click G):** Clicked cell G (1) → neighbors D (1), H (1) → remain 1.
  - **Step 7 (click G):** Clicked cell G (1) → neighbors D (1), H (1) → remain 1.

#### **Glyph g2**
- **Rule:** When the clicked cell is **1**, the neighbor becomes **1** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to neighbors of the clicked cell (left and down) when the clicked cell is **1**.
- **Evidence:**
  - **Step 1 (click C):** Clicked cell C (1) → neighbor B (0) becomes 1; neighbor D (1) remains 1.
  - **Step 6 (click B):** Clicked cell B (1) → neighbors A (0), C (0), E (0) remain 0. **Conflict:** This contradicts the rule, but the rule may depend on stencil (e.g., only certain neighbors are affected).

#### **Glyph g3**
- **Rule:** When the clicked cell is **1**, the neighbor remains **0** if it is **0**, and remains **1** if it is **1**.
- **Applicability:** This rule applies to neighbors of the clicked cell (up, down, left) when the clicked cell is **1**.
- **Evidence:**
  - **Step 3 (click F):** Clicked cell F (1) → neighbors C (0), I (0), E (0) remain 0.

---

**Unresolved Cases:**
- **Glyph g2:** Inconsistent behavior in **Step 6** (neighbors remain 0 when clicked=1 and neighbor=0), suggesting possible stencil-dependent rules or untested scenarios.
- **Glyph g1:** No conflicting evidence, but the rule is inferred from consistent steps.

**Application Procedure:**
1. **For g1:** When clicking a cell with glyph g1, if the clicked cell is **1**, flip neighbors that are **0** to **1** and leave **1** neighbors unchanged.
2. **For g2:** When clicking a cell with glyph g2, if the clicked cell is **1**, flip neighbors that are **0** to **1** and leave **1** neighbors unchanged. Note that stencil (e.g., left/down neighbors) may affect applicability.
3. **For g3:** When clicking a cell with glyph g3, if the clicked cell is **1**, leave neighbors unchanged regardless of their original state.

**Notes:**
- The rules are derived from observed transitions in the trajectory. Inconsistent behavior (e.g., Step 6 for g2) may indicate untested scenarios or stencil-specific rules not fully specified.
