---
name: state-prediction-p02-h03
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **flips to 1** (e.g., step 5: H (0) → G (0) → 1).
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1** (e.g., step 2: A (0) → B (0) → 0).
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 2: A (0) → D (0) → 0).
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 0** (e.g., step 2: A (0) → D (0) → 0).
- **Uncertainty**: Contradictions in step 2 and step 5 suggest the rule may vary by neighbor, but the problem states glyphs share rules. This may indicate an incomplete or inconsistent dataset.

#### **Glyph g2**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 3: E (1) → D (0) → 0).
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **flips to 1** for some neighbors (e.g., step 7: C (0) → B (0) → 1) but **remains 0** for others (e.g., step 7: C (0) → F (0) → 0).
- **Uncertainty**: Inconsistent behavior in step 7 suggests the rule may depend on the neighbor's position or stencil (e.g., down_right vs. left).

#### **Glyph g3**
- **Clicked Cell Rule**: Flips its value (0 → 1 or 1 → 0).
- **Neighbor Rule**: 
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **flips to 0** (e.g., step 1: G (1) → H (1) → 0).
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0** (e.g., step 1: G (1) → D (0) → 0).
- **Uncertainty**: No observed cases where g3 affects neighbors with other values, but the rule applies to all neighbors.

---

### Application Procedure
1. **Click a cell**: Determine its glyph (g1, g2, g3) and its current value (0 or 1).
2. **Flip the clicked cell**: Change its value (0 → 1 or 1 → 0).
3. **Update neighbors**:
   - **For g1**: Apply the neighbor rule based on (clicked, neighbor) pairs.
   - **For g2**: Apply the neighbor rule, noting possible inconsistencies.
   - **For g3**: Apply the neighbor rule for (1,1) → 0 and (1,0) → 0.
4. **Apply all changes simultaneously** using the original board state.

---

### Supported Rules
- **g1**: Clicked cell flips; neighbors flip to 1 if (0,0), remain 0 otherwise.
- **g2**: Clicked cell flips; neighbors depend on position and (clicked, neighbor) pairs.
- **g3**: Clicked cell flips; neighbors flip to 0 if (1,1), remain 0 otherwise.

### Unresolved Cases
- **g1** and **g2** exhibit inconsistent neighbor behavior in some steps, suggesting potential errors in the dataset or incomplete rules. Further observations are needed to resolve these discrepancies.
