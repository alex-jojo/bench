---
name: state-prediction-p12-h13
description: |
  Skill: Glyph-Specific State Rules for Instance P12 (Delegates Core Toggle)
---

# State-Transition Rules for Glyphs in Instance P12

## Purpose
Define glyph-specific transition behavior after delegating the universal cell toggle operation to [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion]

## When to Use
When applying glyph-specific rules to the board state of instance P12, after the base cell toggle is executed

## Inputs / Expected Context
- Current board state with cell values (0 or 1)
- Identification of the clicked cell's position and glyph type
- Original state for simultaneous application of all changes

## Workflow
### Glyph g1
- **Observations**: 
  - Clicking **I** (g1) when `1` changed it to `0` (Trajectory H13, Step 2).
  - Clicking **B** (g1) when `0` changed it to `1` (Trajectory H13, Step 5).
- **Rule**: Clicking a **g1** cell toggles its value (0 ↔ 1). This operation is handled by [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion]. No neighbor effects are triggered.
- **Application**: Execute [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion] for g1 cells. No additional changes to neighboring cells.

### Glyph g2
- **Observations**: 
  - No clicks on **g2** cells (A, D, E) occurred in trajectory H13. No changes to g2 cells were observed.
- **Rule**: **Unknown**. The trajectory provides no evidence to infer the transition rule for g2. Further observations are required to determine its behavior.
- **Application**: Cannot be determined from this data. Clicking g2 cells may follow a different rule (e.g., toggling neighbors, flipping self, or other logic) that is not captured here.

### Glyph g3
- **Observations**: 
  - Clicking **H** (g3) when `1` changed it to `0` (Trajectory H13, Step 1).
  - Clicking **G** (g3) when `0` changed it to `1` (Trajectory H13, Step 3).
  - Clicking **C** (g3) when `1` changed it to `0` (Trajectory H13, Step 4).
- **Rule**: Clicking a **g3** cell toggles its value (0 ↔ 1). This operation is handled by [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion]. No neighbor effects are triggered.
- **Application**: Execute [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion] for g3 cells. No additional changes to neighboring cells.

---

### Unresolved Cases
- **g2**: No observed transitions for g2 cells in this trajectory. The rule for g2 cannot be inferred from the given data.
- **Boundary Behavior**: The rules for g1 and g3 do not involve neighboring cells, so boundary clipping is irrelevant for these glyphs in this case. No evidence of chained clicks or boundary-specific exceptions exists in the trajectory.

### Summary
- **g1** and **g3** delegate value inversion to [reuse skill: cell-toggle | when: any cell click | provides: self-value inversion]. No neighbor effects are triggered for these glyphs.
- **g2** requires additional data to determine its rule.
