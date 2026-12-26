---
name: state-prediction-p07-h06
description: |
  Skill for Instance P07 with cell-self-toggle reuse
---

# Skill for Instance P07

## Purpose
Apply glyph-specific toggle rules for Instance P07, reusing the `cell-self-toggle` atomic skill for core cell value inversion.

## When to Use
When executing a click on a cell in Instance P07's 3x3 grid, following glyph-specific rules for g1, g2, and g3.

## Inputs / Expected Context
- Current board state (cells A-I with values 0/1)
- Clicked cell's glyph (g1, g2, or g3)
- Clicked cell's value (0 or 1)

## Workflow
1. Check the value of the clicked cell before the click.
2. [reuse skill: cell-self-toggle | when: cell is clicked | provides: toggle value]
3. Apply the change to the clicked cell only.
4. Use the original board state for simultaneous updates.
5. Clip changes at board boundaries if necessary.

## Verification
- For **g2** and **g3** clicks, confirm only the clicked cell's value has changed.
- For **g1** clicks, no verification possible due to lack of observed behavior.

## Constraints / Guardrails
- **g1** rules are unresolved (no evidence in trajectory).
- [reuse skill: cell-self-toggle] assumes no glyph-specific behavior beyond value inversion.
- Neighbor interactions are explicitly excluded by design.

## Output
Board state updated according to glyph-specific rules, with self-toggle operations delegated to [reuse skill: cell-self-toggle] where applicable.

### Glyph g1
- **Observations**: No recorded clicks on any g1 cells in the trajectory.
- **Evidence**: Insufficient to determine a transition rule. No changes to g1 cells were observed.
- **Unresolved Cases**: Cannot infer any rule for g1 based on this trajectory. Alternative explanations include no effect, toggling, or conditional behavior.
- **Application**: Not applicable. Further data required.

### Glyph g2
- **Observations**:
  - Click on **A** (g2, value 1) → toggled to 0.
  - Click on **H** (g2, value 1) → toggled to 0.
- **Evidence**: All clicks on g2 cells with value 1 resulted in toggling to 0. No neighboring cells changed.
- **Unresolved Cases**: No evidence of conditional behavior (e.g., toggling neighbors when value is 0). Limited to single-cell toggling.
- **Application**: [reuse skill: cell-self-toggle | when: clicking g2 cell | provides: toggle cell value 0↔1 without neighbor effects]

### Glyph g3
- **Observations**:
  - Click on **E** (g3, value 1) → toggled to 0.
  - Click on **D** (g3, value 0) → toggled to 1.
- **Evidence**: Clicks on g3 cells toggled their value regardless of initial state (0 ↔ 1). No neighboring cells changed.
- **Unresolved Cases**: No evidence of conditional behavior (e.g., affecting neighbors when value is 0). Limited to single-cell toggling.
- **Application**: [reuse skill: cell-self-toggle | when: clicking g3 cell | provides: toggle cell value 0↔1 without neighbor effects]
