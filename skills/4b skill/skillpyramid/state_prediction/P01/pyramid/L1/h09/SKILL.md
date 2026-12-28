---
name: state-prediction-p01-h09
description: |
  Skill Output
---

### Skill Output

#### **Inferred Rules for Glyphs g1, g2, and g3**

**g1**  
- **Rule**: Clicking a cell with glyph `g1` flips its value (0 → 1, 1 → 0).  
- **Evidence**:  
  - Clicking `I` (g1, 0 → 1) and `H` (g1, 0 → 1) in the trajectory shows no neighbor changes.  
  - This suggests the rule applies only to the clicked cell, not its neighbors.  

**g2**  
- **Rule**: **Unverified**.  
- **Evidence**:  
  - No clicks on `g2` cells (e.g., `E`, `F`, `G`) are recorded in the trajectory.  
  - The initial state and goal involve `E` (g2) changing from 1 → 0, but no steps involving `g2` are provided.  
  - **Uncertainty**: The rule for `g2` cannot be determined from the given data.  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips its value (0 → 1, 1 → 0).  
- **Evidence**:  
  - Clicking `C` (g3, 0 → 1), `D` (g3, 1 → 0), and `B` (g3, 1 → 0) in the trajectory shows no neighbor changes.  
  - This aligns with the `g1` rule, but `g3` and `g1` may share the same rule based on the data.  

---

#### **Application Procedure**  
1. **For g1 or g3**:  
   - [reuse skill: flip-cell | when: glyph is g1 or g3 | provides: cell flip and neighbor updates]  
   - This skill handles flipping the clicked cell and applying neighbor modifications as defined by the glyph.  

2. **For g2**:  
   - **No recorded data** to determine the rule.  
   - **Assumption**: The rule may involve neighbor interactions, but this requires further observations.  

---

#### **Workflow**  
1. Identify the glyph of the clicked cell.  
2. Check the clicked cell's original value (0 or 1).  
3. [reuse skill: flip-cell | when: glyph is g1 or g3 | provides: cell flip and neighbor updates]  
4. Apply neighbor modifications based on the glyph and the original values of the clicked cell and its neighbors.  
5. Update the board simultaneously using the original state before the click.  

#### **Verification**  
- Confirm the clicked cell's value has flipped.  
- Verify neighbor values match the neighbor_table_00_01_10_11 based on the clicked cell's original value and neighbor's original value.  

#### **Constraints / Guardrails**  
- Only apply neighbor modifications as defined by the glyph and cell state.  
- Clip at board boundaries; ignore cells outside the board.  
- Do not chain clicks; apply all changes simultaneously.  

#### **Output**  
- The clicked cell's value flipped (0↔1).  
- Neighboring cells updated according to the glyph-specific rules.
