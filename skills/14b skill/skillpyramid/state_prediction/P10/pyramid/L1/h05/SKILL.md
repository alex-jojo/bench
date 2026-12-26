---
name: state-prediction-p10-h05
description: |
  Skill for Instance P10: Glyph Transition Rules with Reused Toggle Operation
---

# Skill for Instance P10: Glyph Transition Rules

## Glyph g1
**Rule**: Clicking a g1 cell flips the clicked cell itself, regardless of its original value (0 or 1). No neighboring cells are affected.

**Evidence**:
- **Step 1**: Clicking D (g1, value 1) flips D from 1 → 0. No other changes.
- **Step 3**: Clicking B (g1, value 1) flips B from 1 → 0. No other changes.
- **Step 8**: Clicking H (g1, value 0) flips H from 0 → 1. No other changes.

**Application Procedure**: 
[reuse skill: toggle-clicked-cell-value | when: g1 cell clicked | provides: toggle cell value only]

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the clicked cell itself, regardless of its original value (0 or 1). No neighboring cells are affected.

**Evidence**:
- **Step 4**: Clicking F (g2, value 1) flips F from 1 → 0. No other changes.
- **Step 7**: Clicking E (g2, value 0) flips E from 0 → 1. No other changes.

**Application Procedure**: 
[reuse skill: toggle-clicked-cell-value | when: g2 cell clicked | provides: toggle cell value only]

---

## Glyph g3
**Rule**: 
- If the clicked g3 cell is **0**, flip the clicked cell and its **left neighbor**.
- If the clicked g3 cell is **1**, flip only the clicked cell.

**Evidence**:
- **Step 2**: Clicking A (g3, value 1) flips A from 1 → 0. No other changes.
- **Step 5**: Clicking C (g3, value 1) flips C from 1 → 0. No other changes.
- **Step 6**: Clicking C (g3, value 0) flips C from 0 → 1 and its left neighbor B from 0 → 1.

**Application Procedure**:
1. Check the value of the clicked g3 cell.
2. If the value is **0**:
   a. [reuse skill: toggle-clicked-cell-value | when: g3 cell clicked | provides: toggle cell value only]
   b. Flip the left neighbor (clip at board boundaries if needed).
3. If the value is **1**:
   a. [reuse skill: toggle-clicked-cell-value | when: g3 cell clicked | provides: toggle cell value only]

---

## Unresolved Cases
- **g1 and g2**: The evidence only includes cases where clicking these glyphs flips the clicked cell. No observations test whether clicking them affects neighbors, but the rules are supported by all available data. The toggle operation is now reused for these glyphs.
- **g3**: The rule for clicking a 0 is supported by one case (step 6), but no other instances of g3 being clicked on 0 are observed. The rule for 1 is supported by two cases. Further data would be needed to confirm the rule for g3 when clicked on 0 in different contexts.
