---
name: state-prediction-p01-h14
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1:**
- **Transition Rule:** When a `g1` button is clicked, it **flips** (0 → 1 or 1 → 0). Neighbors are updated based on the neighbor_table_00_01_10_11, which is:
  - **00 → 0**, **01 → 1**, **10 → 0**, **11 → 1**.
- **Applicability:** Applies to all `g1` buttons (A, H, I). 
- **Unresolved Case:** In step 7 (clicking I), the clicked cell (I) is 0, but the after state shows no change. This suggests a possible inconsistency in the data or an exception not captured by the rule.

**g2:**
- **Transition Rule:** When a `g2` button is clicked, it **flips**. Neighbors are updated based on the neighbor_table_00_01_10_11:
  - **00 → 0**, **01 → 1**, **10 → 0**, **11 → 1**.
- **Applicability:** Applies to all `g2` buttons (E, F, G).
- **Evidence:** Steps 3, 4, and 6 show consistent flipping of `g2` cells with neighbor updates.

**g3:**
- **Transition Rule:** When a `g3` button is clicked, it **flips**. Neighbors are updated based on the neighbor_table_00_01_10_11:
  - **00 → 0**, **01 → 1**, **10 → 0**, **11 → 1**.
- **Applicability:** Applies to all `g3` buttons (B, C, D).
- **Evidence:** Step 5 shows flipping of `g3` (D) with neighbor updates.

---

#### **Application Procedure**

1. **Identify Glyph:** Determine the glyph of the clicked button (g1, g2, or g3).
2. **Check State:** Verify the clicked cell's original value (0 or 1).
3. **Flip Clicked Cell:** If the glyph is g1, g2, or g3, flip the clicked cell.
4. **Update Neighbors:** Apply the neighbor_table_00_01_10_11 based on the clicked cell's original value and each neighbor's original value.
5. **Simultaneous Updates:** Apply all changes simultaneously using the original board state.

---

#### **Supporting Evidence**

- **g1:** Steps 1, 2, 7, and 8 show flipping of `g1` cells (A, H, I) with consistent neighbor updates (e.g., step 1: I flips to 1; step 7: inconsistency in data).
- **g2:** Steps 3, 4, and 6 show flipping of `g2` cells (E, F, G) with neighbor updates.
- **g3:** Step 5 shows flipping of `g3` (D) with neighbor updates.

---

#### **Unresolved Cases**

- **g1:** Step 7 (clicking I) results in no change, conflicting with the rule. This could indicate an exception or data inconsistency. Further observations are needed to resolve this.

# Flip Cell

## Purpose
Flips the clicked cell's value (0↔1) and applies neighbor modifications based on the glyph and the cell's original state.

## When to Use
- When a cell is clicked and needs to be toggled.
- When the glyph and cell state determine neighbor interactions.

## Inputs / Expected Context
- The clicked cell's glyph (g1, g2, or g3).
- The clicked cell's original value (0 or 1).
- The original values of neighboring cells.

## Workflow
[reuse skill: flip-cell | when: cell clicked | provides: cell flip and neighbor updates]

## Verification
- Confirm the clicked cell's value has flipped.
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.

## Constraints / Guardrails
- Only apply neighbor modifications as defined by the glyph and cell state.
- Clip at board boundaries; ignore cells outside the board.
- Do not chain clicks; apply all changes simultaneously.

## Output
- The clicked cell's value flipped (0↔1).
- Neighboring cells updated according to the glyph-specific rules.
