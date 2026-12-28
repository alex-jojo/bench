---
name: state-prediction-p08-h14
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1**  
- **Rule**: Clicking a cell with glyph `g1` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g1`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 1 (click E): E changed from `1` → `0`.  
  - Step 2 (click G): G changed from `1` → `0`.  
  - Step 3 (click C): C changed from `1` → `0`.  
  - Step 4 (click F): F changed from `0` → `1`.  
  - Step 5 (click I): I changed from `1` → `0`.  
  - Step 7 (click A): A changed from `0` → `1`.  
  - **Exception**: Step 6 (click B) did not change B (from `1` → `1`). This may indicate an edge case or data inconsistency.  

**g2**  
- **Rule**: Clicking a cell with glyph `g2` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g2`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 2 (click G): G changed from `1` → `0`.  
  - Step 3 (click C): C changed from `1` → `0`.  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips its value (0 → 1, 1 → 0).  
- **Applicability**: Applies to all cells with glyph `g3`, regardless of their position or value before the click.  
- **Evidence**:  
  - Step 4 (click F): F changed from `0` → `1`.  

#### **Unresolved Cases**  
- **g1** in Step 6 (click B): The cell value remained `1`, contradicting the flip rule. This could be due to an edge case (e.g., the cell is in a corner or boundary) or a data inconsistency. Further observations are needed to confirm.  
- **Neighbor Effects**: The rules do not mention neighbor changes, as no neighbors were affected in any step. This suggests that the rule for all glyphs only affects the clicked cell itself.  

#### **Application Procedure**  
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Cell Value**: Before clicking, note the cell's current value (0 or 1).  
3. **Apply Rule**: Flip the cell's value (0 → 1, 1 → 0).  
4. **No Neighbor Changes**: No neighbors are modified by this rule.  

**Note**: The rule for `g1` in Step 6 is inconsistent with the flip rule, suggesting potential exceptions or errors in the data. Further trajectories are required to resolve this ambiguity.

# Cell Flip Atomic Operation  

## Purpose  
Flips the value of a clicked cell (0→1 or 1→0) without modifying neighboring cells.  

## When to Use  
- When a cell with glyph `g1`, `g2`, or `g3` is clicked.  
- When the goal requires toggling a single cell's state independently.  

## Inputs / Expected Context  
- A cell with glyph `g1`, `g2`, or `g3`.  
- The cell's current value (0 or 1) before the click.  

## Workflow  
[reuse skill: cell-flip-atomic | when: clicking a cell with glyph g1, g2, or g3 | provides: flips the value of a clicked cell (0↔1) without affecting neighbors]  

## Verification  
- Confirm the clicked cell's value toggles (0→1 or 1→0).  
- Ensure no changes occur to adjacent cells.  

## Constraints / Guardrails  
- Applies only to cells with glyphs `g1`, `g2`, or `g3`.  
- Neighbors are clipped at board edges and not modified.  
- No neighbor-based rules or stencils are applied.  

## Output  
- The clicked cell's value is flipped (0↔1).  
- All other cells remain unchanged.
