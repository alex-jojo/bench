---
name: state-prediction-p07-h05
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### Glyph g1
**Observations:**
- Clicking **I** (g1, value 0) toggles it to 1 (Trajectory H05, Step 1).
- Clicking **G** (g1, value 1) toggles it to 0 (Trajectory H05, Step 4).

**Rule:**
[reuse skill: cell-self-toggle | when: clicking a g1 cell | provides: toggles cell value 0↔1 without neighbor effects]

**Application:**
[reuse skill: cell-self-toggle | when: clicking a g1 cell | provides: toggles cell value 0↔1 without neighbor effects]

---

#### Glyph g2
**Observations:**
- Clicking **F** (g2, value 1) toggles it to 0 (Trajectory H05, Step 2).
- Clicking **H** (g2, value 1) toggles it to 0 (Trajectory H05, Step 3).

**Rule:**
[reuse skill: cell-self-toggle | when: clicking a g2 cell | provides: toggles cell value 0↔1 without neighbor effects]

**Application:**
[reuse skill: cell-self-toggle | when: clicking a g2 cell | provides: toggles cell value 0↔1 without neighbor effects]

---

#### Glyph g3
**Observations:**
- Clicking **D** (g3, value 1) toggles it to 0 (Trajectory H05, Step 5).
- Clicking **E** (g3, value 1) toggles it to 0 (Trajectory H05, Step 6).

**Rule:**
[reuse skill: cell-self-toggle | when: clicking a g3 cell | provides: toggles cell value 0↔1 without neighbor effects]

**Application:**
[reuse skill: cell-self-toggle | when: clicking a g3 cell | provides: toggles cell value 0↔1 without neighbor effects]

---

### Unresolved Cases
- **Neighbor effects:** The trajectory only shows toggling of the clicked cell. No evidence of neighbor changes, even though the problem suggests that glyphs might have state-dependent neighbor interactions. This remains untested.
- **State-dependent rules:** The data does not distinguish between clicking a 0 or 1 for any glyph. All observed transitions involved toggling, but this could be coincidental.

### Summary
All three glyphs (g1, g2, g3) appear to follow the same rule: **clicking toggles the cell's value (0 ↔ 1), with no effect on neighbors**. This rule is now delegated to the `cell-self-toggle` atomic skill, which handles the core operation of flipping a cell's value without neighbor interactions. The lack of neighbor interactions or state-dependent effects in the provided trajectory leaves those possibilities untested.

## Inputs / Expected Context
- The current value of the clicked cell (0 or 1)
- Confirmation that neighbor cells should remain unchanged

## Workflow
1. Check the value of the clicked cell before the click.
2. [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle value]
3. Use the original board state for simultaneous updates.

## Verification
Confirm that only the clicked cell's value has changed, and all other cells remain in their pre-click state.

## Constraints / Guardrails
- Does not affect neighboring cells
- Assumes no glyph-specific behavior beyond value inversion
- Requires explicit delegation from higher-level skills that handle glyph-specific rules

## Output
The clicked cell's value is flipped (0↔1), with all other cells unchanged.
