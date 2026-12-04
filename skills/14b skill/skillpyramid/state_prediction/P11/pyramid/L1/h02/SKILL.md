---
name: state-prediction-p11-h02
description: |
  Skill: Glyph Transition Rules for Instance P11
---

# Glyph Transition Rules for Instance P11

## Purpose
Define glyph-specific conditions for triggering the [reuse skill: cell-toggle | when: any g1/g2/g3 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)] operation based on observed transitions in trajectory H02.

## When to Use
When a cell is clicked, and its glyph type (g1, g2, or g3) requires toggling its value (0 ↔ 1) as per observed transitions in trajectory H02.

## Inputs / Expected Context
- A 3×3 grid with cells labeled A-I (ABCDEFGHI) containing values 0 or 1.
- A click event on a specific cell identified by its position and glyph.

## Workflow
1. Identify the clicked cell's glyph type (g1, g2, or g3).
2. Check the cell's current value (0 or 1) before the click.
3. [reuse skill: cell-toggle | when: any g1/g2/g3 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]
4. Ensure changes are applied simultaneously using the original board state before the click.
5. Clip changes at board boundaries and leave unaffected cells unchanged.

## Verification
- Confirm that only the clicked cell's value is toggled (0 ↔ 1) via the [reuse skill: cell-toggle] operation.
- Verify that the toggle operation is applied consistently across all glyphs (g1, g2, g3) as per trajectory H02 evidence.

## Constraints / Guardrails
- Delegation to [reuse skill: cell-toggle] ensures no neighboring cells are modified and no chained clicks occur.
- Apply glyph-specific rules only when evidence supports toggling (e.g., g1 toggles on 1, g2 toggles on 0 or 1, g3 toggles on 0).

## Output
A board state where the clicked cell's value is toggled (0 ↔ 1) according to glyph-specific rules, with no changes to other cells.
```

--- 

### Glyph-Specific Rules

#### **g1: Toggle the clicked cell**
- **Evidence**: Clicking **F** (g1, value **1**) in trajectory **H02** changed it to **0**. No other cells changed.
- **Application**: [reuse skill: cell-toggle | when: any g1 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]
- **Unresolved**: No evidence of neighbor effects when clicking **g1** on **0** (only **1** was tested).

#### **g2: Toggle the clicked cell**
- **Evidence**: 
  - Clicking **E** (g2, value **0**) in trajectory **H02** changed it to **1**.
  - Clicking **C** (g2, value **1**) later in the same trajectory changed it to **0**.
- **Application**: [reuse skill: cell-toggle | when: any g2 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]
- **Unresolved**: The rule is consistent with toggling, but no neighbor effects were observed. The instruction mentions potential neighbor effects based on cell value, but this remains untested for **g2**.

#### **g3: Toggle the clicked cell**
- **Evidence**: Clicking **A** (g3, value **0**) in trajectory **H02** changed it to **1**. No other cells changed.
- **Application**: [reuse skill: cell-toggle | when: any g3 cell clicked | provides: toggle clicked cell's value (0 ↔ 1)]
- **Unresolved**: No evidence of neighbor effects when clicking **g3** on **1** (only **0** was tested).

---

### Summary
- **All glyphs (g1, g2, g3)** appear to toggle the clicked cell's value (0 ↔ 1) when clicked, as supported by trajectory **H02** evidence.
- **Shared operation**: The [reuse skill: cell-toggle] is applied universally for toggling, with glyph-specific rules defining when to trigger it.
- **No neighbor effects** were observed in the given trajectory, though the instruction allows for such possibilities. Further testing would be required to confirm or rule out neighbor interactions.
