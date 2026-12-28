---
name: state-prediction-p05-h18
description: |
  Skill Output
---

### Skill Output

#### **Glyph g1**
- **Rule**: [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1 | provides: state transition rules]
  - **Neighbor Table**:
    - (0, 0) → 1 (A flips from 0→1)
    - (0, 1) → 0 (C flips from 1→0)
  - **Example**: Clicking **B** (g1) when it's 0 flips it to 1, and **A** (0→1), **C** (1→0).
- **When clicked on a cell with value **1**, it flips to **0** with no neighbor changes.
  - **Example**: Clicking **F** (g1) when it's 1 flips to 0, and no neighbors change.

**Uncertainty**: No explicit example of g1 being clicked on a 0 cell with different neighbor states (e.g., neighbor is 1 but flips to 0). The rule assumes neighbor behavior based on observed patterns.

---

#### **Glyph g2**
- **Rule**: [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g2 | provides: state transition rules]
  - **Neighbor Table**:
    - (0, 0) → 1 (H flips from 0→1)
  - **Example**: Clicking **G** (g2) when it's 0 flips it to 1, and **H** (0→1).
- **When clicked on a cell with value **1**, it flips to **0**, and the **right (H)** neighbor flips from 1→0.
  - **Neighbor Table**:
    - (1, 1) → 0 (H flips from 1→0)
  - **Example**: Clicking **G** (g2) when it's 1 flips to 0, and **H** (1→0).

**Uncertainty**: No explicit example of g2 being clicked on a 0-valued cell with a neighbor value of 1. The rule assumes neighbor behavior based on observed patterns.

---

#### **Glyph g3**
- **Rule**: [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g3 | provides: state transition rules]
  - **Example**: Clicking **E** (g3) when it's 1 flips to 0, and no neighbors change.
- **When clicked on a cell with value **0**, it flips to **1** (rule inferred from pattern).

**Uncertainty**: No explicit example of g3 being clicked on a 0-valued cell. The rule is based on observed flips for 1-valued cells.

---

### **Application Procedure**
1. **For g1**:
   - [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1 | provides: state transition rules]
2. **For g2**:
   - [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g2 | provides: state transition rules]
3. **For g3**:
   - [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g3 | provides: state transition rules]

### **Unresolved Cases**
- **g1** and **g2** rules for 0-valued cells on neighbors with value **1** are not fully verified due to limited trajectory data.
- **g3** behavior on 0-valued cells is untested and inferred.

### **Supported Rules**
- **g1**: Flips cell and neighbors based on original values.
- **g2**: Flips cell and specific neighbor (H) based on original cell value.
- **g3**: Flips cell on 1-valued cells.

```text
# State-Transition Rules for Glyphs g1, g2, g3

## Purpose
Implements core state transitions for glyphs g1, g2, and g3, including cell flips and neighbor modifications based on the clicked cell's value and glyph type.

## When to Use
- When a cell with glyph g1, g2, or g3 is clicked.
- To apply standardized state transitions for all three glyphs.

## Inputs / Expected Context
- The glyph of the clicked cell (g1, g2, or g3).
- The original value of the clicked cell (0 or 1).
- The original state of neighboring cells (if applicable).

## Workflow
1. Identify the glyph of the clicked cell.
2. Check the clicked cell's original value (0 or 1).
3. Apply glyph-specific rules via [reuse skill: state-transition-rules-g1-g2-g3 | when: glyph is g1/g2/g3 | provides: state transition rules].
4. Update all cells simultaneously using the original board state.

## Verification
- Confirm cell flips (0↔1) match expected values.
- Verify neighbor changes follow glyph-specific rules (down/right neighbors).
- Ensure no boundary violations or unintended side effects.

## Constraints / Guardrails
- Clip at board boundaries for neighbor checks.
- Only apply neighbor changes if the neighbor exists.
- Rules are based on observed patterns in the trajectory; untested cases may require further refinement.
- Do not chain clicks or modify cells beyond the defined rules.

## Output
Updated state of clicked cell and affected neighbors after applying glyph-specific rules.
