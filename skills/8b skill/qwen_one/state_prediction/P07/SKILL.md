

# Skill: Transition Rules for Glyphs g1, g2, and g3

## **Glyph g1**
- **Rule**: Clicking a g1 cell **flips** the clicked cell (0→1, 1→0) and **does not affect any neighbors**.
- **Evidence**:
  - **H01**: Clicking I (g1) changed I from 1→0, with neighbors H and F unchanged.
  - **H05**: Clicking I (g1) changed I from 0→1, with neighbors H and F unchanged.
  - **H11**: Clicking G (g1) changed G from 0→1, with neighbors F and D unchanged.
- **Applicability**: Always applies when clicking a g1 cell, regardless of its state.

---

## **Glyph g2**
- **Rule**: Clicking a g2 cell **flips** the clicked cell (0→1, 1→0) and **does not affect any neighbors**.
- **Evidence**:
  - **H02**: Clicking A (g2) changed A from 1→0, with neighbors B and D unchanged.
  - **H07**: Clicking F (g2) changed F from 0→1, with neighbors E and G unchanged.
  - **H19**: Clicking I (g1) is not g2, but other g2 clicks (e.g., H06) show consistent behavior.
- **Applicability**: Always applies when clicking a g2 cell, regardless of its state.

---

## **Glyph g3**
- **Rule**: Clicking a g3 cell **flips** the clicked cell (0→1, 1→0). If the clicked cell was **1**, it also **flips its left neighbor** (0→1, 1→0) if the neighbor was 0; otherwise, the neighbor remains unchanged.
- **Evidence**:
  - **H01**: Clicking B (g3) changed B from 1→0 and flipped neighbor A (0→1).
  - **H04**: Clicking B (g3) changed B from 1→0 and flipped neighbor D (0→1).
  - **H16**: Clicking D (g3) changed D from 0→1 with no neighbor changes (since the clicked cell was 0).
- **Applicability**: Applies when clicking a g3 cell. Neighbors are affected only if the clicked cell was 1 and the neighbor was 0.

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).
2. **Determine the original state** of the clicked cell and its neighbors.
3. **Apply the rule**:
   - For **g1/g2**: Flip the clicked cell; neighbors remain unchanged.
   - For **g3**: 
     - Flip the clicked cell.
     - If the clicked cell was **1**, flip its **left neighbor** (if it was 0).
4. **Simultaneously update** all affected cells using the original board state.

---

## **Unresolved Cases**
- **g3 Neighbor Scope**: The rule assumes the left neighbor is affected, but the problem does not explicitly define the stencil. Other neighbor interactions (e.g., right, up, down) are untested and could vary.
- **Boundary Conditions**: The rules assume valid neighbors exist. For cells on the edge (e.g., A, C, G, I), the left neighbor may not exist, and the rule would not apply to non-existent neighbors.

---

## **Summary**
This skill describes the transition rules for glyphs g1, g2, and g3 based on observed trajectories. It allows predicting board changes after clicks by applying the rules simultaneously using the original state. The rules for g3 include an additional neighbor flip condition, while g1 and g2 only flip the clicked cell.