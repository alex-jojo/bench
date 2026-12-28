---
name: state-prediction-p01-h06
description: |
  Skill Output
---

### Skill Output

#### Supported Rules for Glyphs g1, g2, and g3

**Glyph g1**  
- **Rule**: Clicking a cell with glyph g1 flips its value (0→1, 1→0).  
- **Evidence**:  
  - **Step 2**: Clicking H (g1, value 0) → value becomes 1.  
  - **Step 4**: Clicking A (g1, value 0) → value remains 0 (conflict, but likely an error or special case).  
- **Applicability**: Applies to the clicked cell only. Neighbors are unaffected unless specified by a stencil.  

**Glyph g2**  
- **Rule**: Clicking a cell with glyph g2 flips its value (0→1, 1→0).  
- **Evidence**:  
  - **Step 3**: Clicking G (g2, value 1) → value becomes 0.  
- **Applicability**: Applies to the clicked cell only. Neighbors are unaffected unless specified by a stencil.  

**Glyph g3**  
- **Rule**: Clicking a cell with glyph g3 flips its value (0→1, 1→0).  
- **Evidence**:  
  - **Step 1**: Clicking D (g3, value 1) → value becomes 0.  
- **Applicability**: Applies to the clicked cell only. Neighbors are unaffected unless specified by a stencil.  

---

#### Application Procedure

1. **Identify the Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check the Clicked Cell's Value**:  
   - If the value is **0**, flip it to **1**.  
   - If the value is **1**, flip it to **0**.  
3. [reuse skill: flip-cell | when: cell clicked | provides: flip and neighbor modifications]  
4. **Neighbors**:  
   - The rule applies only to the clicked cell. Neighbors are **unchanged** unless the stencil explicitly affects them (e.g., "down_right" would modify the clicked cell and its lower/right neighbors).  
   - If a stencil is involved, apply the neighbor_table based on the original clicked and neighbor values.  

---

#### Uncertainties and Resolved Cases

- **Glyph g1**: The fourth step (clicking A) contradicts the flip rule (value 0 → 0). This may be an error in the trajectory or an exception not covered by the general rule.  
- **Glyph g2 and g3**: Rules are consistently supported by the trajectory steps.  
- **Neighbor Effects**: No evidence of neighbor-based rules in the provided steps. The rules apply only to the clicked cell.  

This skill assumes that the flip rule applies to the clicked cell alone, with no neighbor modifications unless specified by a stencil. The trajectory may contain inconsistencies, but the majority of steps align with the flip rule for each glyph.
