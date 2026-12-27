<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1**  
**Rule**: When the clicked cell is **1**, it flips (0→1 or 1→0), and its **up** and **right** neighbors flip.  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g1, value 1) caused **G** (1→0), **D** (0→1), and **H** (1→0) to flip.  
- **Application**: For g1, clicking a 1 flips the cell and its up/down and right neighbors.  

---

#### **Glyph g2**  
**Rule**: When the clicked cell is **0 or 1**, it flips, and its **left** neighbor flips.  
**Supporting Evidence**:  
- **Step 1**: Clicking **C** (g2, value 1) caused **C** (1→0) and **B** (0→1) to flip.  
- **Step 4**: Clicking **C** (g2, value 0) caused **C** (0→1) and **B** (1→0) to flip.  
- **Step 6**: Clicking **A** (g2, value 1) caused **A** (1→0) to flip (no left neighbor).  
**Application**: For g2, clicking any value flips the cell and its left neighbor.  

---

#### **Glyph g3**  
**Rule**: When the clicked cell is **0**, it flips; when it is **1**, no change occurs.  
**Supporting Evidence**:  
- **Step 3**: Clicking **D** (g3, value 1) had no effect.  
- **Step 5**: Clicking **B** (g3, value 0) caused **B** (0→1) to flip.  
**Application**: For g3, clicking a 0 flips the cell; clicking a 1 has no effect.  

---

### **Unresolved Cases**  
- **g3** behavior for 1 is untested in other scenarios (e.g., clicking a g3 cell with value 1 in a different board configuration).  
- **g1** rules for edge cases (e.g., clicking a cell with no up or right neighbors) require further validation.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1/g2/g3).  
2. **Check the clicked cell's value** (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: Flip the cell and its up/right neighbors if the cell is 1.  
   - **g2**: Flip the cell and its left neighbor regardless of the cell's value.  
   - **g3**: Flip the cell only if it is 0; no change if it is 1.  
4. **Simultaneously apply changes** using the original board state (before the click).  

This skill is derived from the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

**Rules for Glyphs g1, g2, and g3:**

- **g1**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.
- **g2**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.
- **g3**: Clicking a cell with value `0` flips it to `1`, and clicking a cell with value `1` flips it to `0`. No neighbors are affected.

**Supporting Evidence:**

- **g1**: Clicking cell E (g1, value 0) flipped it to 1 (Step 3).
- **g2**: Clicking cell C (g2, value 0) flipped it to 1 (Step 2), and clicking cell H (g2, value 1) flipped it to 0 (Step 5).
- **g3**: Clicking cell B (g3, value 1) flipped it to 0 (Step 1), and clicking cell D (g3, value 0) flipped it to 1 (Step 4).

**Application Procedure:**

1. **Identify the glyph** of the clicked cell.
2. **Check the current value** of the clicked cell (0 or 1).
3. **Flip the value** of the clicked cell (0 → 1 or 1 → 0).
4. **No neighbors** are affected by the click, as per the observed transitions.

**Unresolved Cases:**

- The trajectory does not provide evidence of neighbor interactions for any glyph. The rules are inferred solely based on the clicked cell's value, with no changes to neighboring cells. Further observations would be needed to confirm or refute the possibility of neighbor-based rules.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **If the clicked cell is 0:**  
  - Flip the clicked cell to 1.  
  - **No neighbors are affected.**  
- **If the clicked cell is 1:**  
  - Flip the clicked cell to 0.  
  - **Flip the neighbor to the right (if it exists).**  

**Supporting Evidence:**  
- Clicking **I (g1, 0)** in the initial state (001000110) flips I to 1 (001000111).  
- Clicking **G (g1, 1)** in state 001101111 flips G to 0 and H (right neighbor) to 0 (001101001).  

#### **Glyph g3**  
**Rule:**  
- **Regardless of the clicked cell's value (0 or 1):**  
  - Flip the clicked cell.  
  - **No neighbors are affected.**  

**Supporting Evidence:**  
- Clicking **F (g3, 0)** flips F to 1 (001001111).  
- Clicking **D (g3, 0)** flips D to 1 (001101111).  

#### **Glyph g2**  
**Rule:**  
- **No evidence from the trajectory to determine the rule.**  
- The only change to a g2 cell (H) occurred due to a g1 click, not a g2 click.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked cell.**  
2. **Check the original value of the clicked cell (0 or 1).**  
   - For **g1**:  
     - If 0 → flip the cell.  
     - If 1 → flip the cell and flip the right neighbor.  
   - For **g3**:  
     - Flip the cell regardless of its value.  
   - For **g2**:  
     - **No rule can be inferred from the given trajectory.**  

3. **Apply changes simultaneously using the original board state.**  
4. **Clip at boundaries and ignore out-of-bounds neighbors.**  

---

### **Unresolved Cases**  
- **g2 Rule:** No data from the trajectory to infer its behavior.  
- **g1 Rule for 1:** Only confirmed for the right neighbor (H) in the fourth step.  
- **g3 Rule:** No evidence of neighbor effects.  

This skill is grounded in the observed trajectory and applies to the given instance. Unresolved cases require further experimentation or additional data.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - The **up neighbor** is flipped if it is 1 (1 → 0).  
  - The **down neighbor** is unchanged if it is 0 (0 → 0).  
  - **Neighbor_table_00_01_10_11** for g1, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 0  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 3 (clicking E, g1, 0) and step 5 (clicking I, g1, 0).  
  - **Unresolved**: No evidence for (1, 0) or (1, 1) scenarios.

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g1, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: No observed examples for this case.  

---

#### **Glyph g2**
- **Rule when clicked is 0**:  
  - The clicked cell is flipped (0 → 1).  
  - **Neighbors** (right and down) are unchanged.  
  - **Neighbor_table_00_01_10_11** for g2, clicked 0:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): ? (Unobserved)  
    - (1, 1): ? (Unobserved)  
  - **Applicability**: Confirmed in step 1 (clicking A, g2, 0).  

- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Up and left neighbors** are flipped:  
    - If neighbor is 0 → 1  
    - If neighbor is 1 → 0  
  - **Neighbor_table_00_01_10_11** for g2, clicked 1:  
    - (0, 0): 1  
    - (0, 1): 0  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 2 (clicking H, g2, 1).  

---

#### **Glyph g3**
- **Rule when clicked is 1**:  
  - The clicked cell is flipped (1 → 0).  
  - **Neighbors** remain unchanged.  
  - **Neighbor_table_00_01_10_11** for g3, clicked 1:  
    - (0, 0): 0  
    - (0, 1): 1  
    - (1, 0): 0  
    - (1, 1): 1  
  - **Applicability**: Confirmed in step 4 (clicking B, g3, 1).  
  - **Unresolved**: No evidence for clicked 0 scenarios.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the rule** for the glyph and the cell's value:  
   - For **g1**:  
     - If clicked is 0: Flip the cell and up neighbor (if 1).  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
   - For **g2**:  
     - If clicked is 0: Flip the cell, neighbors unchanged.  
     - If clicked is 1: Flip the cell and up/left neighbors (flip based on their values).  
   - For **g3**:  
     - If clicked is 1: Flip the cell, neighbors unchanged.  
4. **Update all cells** simultaneously using the original board state.  
5. **Clip at boundaries** and apply rules independently.  

### **Unresolved Cases**
- **g1** and **g3** have incomplete neighbor_table entries for some (clicked, neighbor) pairs.  
- **g2** and **g3** lack evidence for clicked 0 scenarios.  
- Rules for **g1** when clicked is 1 are untested.  

This skill is grounded in the observed transitions and applies to the given instance. Further testing is required to confirm untested cases.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **Neighbors** (right and up) are **flipped** based on their original values:  
    - If the neighbor is 0, it becomes 1.  
    - If the neighbor is 1, it becomes 0.  
  - **Boundary behavior**: If the cell is at the edge, only applicable neighbors are considered.  

**Evidence**:  
- **Step 1**: Clicking `I` (g1, color 1) → `I` flips to 0. Neighbor `H` (1) remains 1 (contradicts rule), but `H` was flipped in Step 2.  
- **Step 2**: Clicking `G` (g1, color 1) → `G` flips to 0. Neighbor `H` (1) becomes 0, neighbor `E` (0) remains 0.  
- **Inconsistency**: Rule appears inconsistent in Step 1, but Step 2 supports flipping neighbors.  

**Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- No explicit steps involving `g2` in the trajectory. However, the initial state of `H` (g2) is 1. If clicked, it would flip to 0, with no neighbor changes. This aligns with the rule for `g3` (see below).  

**Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - **No neighbors** are affected.  
  - **Boundary behavior**: Only the clicked cell changes.  

**Evidence**:  
- **Step 3**: Clicking `B` (g3, color 0) → `B` flips to 1. Neighbors remain unchanged.  
- **Step 4**: Clicking `F` (g3, color 0) → `F` flips to 1. Neighbors remain unchanged.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the current color** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph**:  
   - For `g1`: Flip the clicked cell, and flip its right and up neighbors based on their original values.  
   - For `g2` and `g3`: Flip the clicked cell only.  
4. **Update the board** using the original state (before the click) for all affected cells.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

### **Unresolved Cases**  
- **Glyph g1**: The rule appears inconsistent in Step 1 (no neighbor change) vs. Step 2 (neighbor change). Further data is needed to clarify.  
- **Glyph g2**: No explicit steps in the trajectory. Rules are inferred based on similarity to `g3`.  

**Terminal Reward**: 1 if the final board matches the goal; 0 otherwise.  
**Note**: This skill is based on the provided trajectory and may require refinement with additional data.
</trajectory_skill>