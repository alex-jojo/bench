---
name: state-prediction-p05-h20
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**
**Rules:**
- When clicked on a **1**, the cell **flips to 0**, and **no neighbors are changed**.
- When clicked on a **0**, the cell **flips to 1**, and **no neighbors are changed** (inferred based on the behavior of g1 in the trajectory).

**Supporting Evidence:**
- **Step 1:** Clicking H (g1, 1) flips H to 0, with no changes to neighbors G (0→0), E (0→0), or I (0→0).
- **No explicit examples for g1 on 0**, but the rule is inferred to be consistent with the observed behavior.

#### **Glyph g2**
**Rules:**
- When clicked on a **0**, the cell **flips to 1**, and **no neighbors are changed**.
- When clicked on a **1**, the cell **flips to 0**, and **no neighbors are changed** (observed in steps 2 and 4).

**Supporting Evidence:**
- **Step 2:** Clicking G (g2, 0) flips G to 1, with neighbors D (0→0) and H (0→0) unchanged.
- **Step 4:** Clicking G (g2, 1) flips G to 0, with neighbors D (0→0) and H (0→0) unchanged.
- **Step 3:** Clicking C (g2, 1) flips C to 0, with neighbors B (0→0) and D (0→0) unchanged.

#### **Glyph g3**
**Rules:**
- **No observed examples** in the trajectory. The rules for g3 cannot be determined from the provided data.
- **Inferred behavior:** Likely follows a similar pattern (cell flip, no neighbor changes) but **uncertain** due to lack of evidence.

---

### Application Procedure
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: state transition rules]
2. Apply glyph-specific rules:
   - **g1**: Flip cell (0↔1). If cell is 0, flip down neighbor (if exists) to 1.
   - **g2**: Flip cell (0↔1). No neighbor changes.
   - **g3**: Flip cell (0↔1). If cell is 0, flip right neighbor (if exists) to 1.
3. Update all cells simultaneously using original board state.

## Purpose
Implements state transitions for glyphs g1, g2, and g3, delegating core logic to shared rules for consistency and reusability.

## When to Use
- When applying state transitions for glyphs g1, g2, or g3.
- To ensure consistent behavior across different glyph types.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1, g2, or g3 | provides: core state transition logic]
2. Apply glyph-specific rules based on the clicked cell's value and glyph type.
3. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules based on observed patterns; untested cases require refinement.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
