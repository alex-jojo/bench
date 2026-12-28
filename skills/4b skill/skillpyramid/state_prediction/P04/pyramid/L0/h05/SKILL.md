---
name: state-prediction-p04-h05
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, and g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - **Uncertain for (0, 0)**: No observed case where a neighbor is 0 when the clicked cell is 0. The rule for this case cannot be determined from the given data.

**Evidence**:  
- Clicking D (g1, original 0) in state `101010111` (neighbors A=1, E=1, G=1) resulted in D flipping to 1, with neighbors unchanged.  
- No case where a neighbor is 0 when the clicked cell is 0.

---

#### **Glyph g2**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - **Uncertain for (0, 0)**: No observed case where a neighbor is 0 when the clicked cell is 0.

**Evidence**:  
- Clicking F (g2, original 0) in state `110011111` (neighbors E=1, I=1) resulted in F flipping to 1, with neighbors unchanged.  
- Clicking B (g2, original 1) in state `110011111` (neighbors A=1, C=0, D=1) resulted in B flipping to 0, with neighbors unchanged.  
- No case where a neighbor is 0 when the clicked cell is 0.

---

#### **Glyph g3**
- **Clicked Cell Behavior**: Flips (0 → 1, 1 → 0).
- **Neighbor Behavior**:
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor **becomes 1**.
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor **remains 1**.
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor **remains 0**.
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor **remains 1**.

**Evidence**:  
- Clicking C (g3, original 0) in state `101110111` (neighbors B=0, I=1) resulted in C flipping to 1, with B becoming 1 and I remaining 1.  
- No other cases for (1, 0) or (1, 1) in g3, but inferred from consistent behavior of flipping the clicked cell and neighbor rules.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1/g2/g3).
2. **Check the clicked cell's original value** (0 or 1).
3. **Determine the neighbors** based on the cell's position (e.g., up, down, left, right).
4. **Apply the rule**:
   - **Flipping**: The clicked cell toggles between 0 and 1.
   - **Neighbors**:
     - For **g1**: Use the neighbor_table entries for (clicked, neighbor) = 01 → 1, 11 → 1, 10 → 0. Assume (0, 0) is unknown.
     - For **g2**: Use the neighbor_table entries for (clicked, neighbor) = 01 → 1, 11 → 1, 10 → 0. Assume (0, 0) is unknown.
     - For **g3**: Use the neighbor_table entries for (clicked, neighbor) = 00 → 1, 01 → 1, 10 → 0, 11 → 1.
5. **Apply changes simultaneously** using the original board state before the click.

### Unresolved Cases
- **Glyph g1 and g2**: The (0, 0) case for neighbors is not observed in the given trajectory. These rules cannot be confirmed without additional data.  
- **Glyph g3**: The (0, 0) case is explicitly observed (neighbor becomes 1), but this is specific to g3 and may not apply to other glyphs.
