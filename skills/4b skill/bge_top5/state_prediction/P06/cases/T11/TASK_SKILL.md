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

<trajectory_skill id="H08">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **right** and **down** neighbors are flipped (0 → 1 or 1 → 0).  

**g2**  
- **When clicked on 1**:  
  - The clicked cell flips (1 → 0).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  
- **When clicked on 0**:  
  - The clicked cell flips (0 → 1).  
  - The **left** neighbor is flipped (0 → 1 or 1 → 0).  

**g3**  
- **Rules not determined from the provided trajectory.**  
  - No explicit steps in the recorded attempts involve clicking a g3 cell.  
  - The initial state includes g3 cells (B, D, F), but their behavior is not observed in the trajectory.  
  - **Uncertainty**: The rules for g3 cannot be inferred from the given data.  

---

#### **Application Procedure**

1. **For g1**:  
   - Click a cell with glyph g1.  
   - If the cell is **1**, flip it to **0** and flip the **right** and **down** neighbors.  
   - If the cell is **0**, flip it to **1** and flip the **right** and **down** neighbors.  

2. **For g2**:  
   - Click a cell with glyph g2.  
   - If the cell is **1**, flip it to **0** and flip the **left** neighbor.  
   - If the cell is **0**, flip it to **1** and flip the **left** neighbor.  

3. **For g3**:  
   - **No rules can be determined** from the provided trajectory.  
   - Further observations or steps involving g3 are required to infer its behavior.  

---

#### **Supporting Evidence**

- **g1**: Confirmed through steps involving E (g1) and G (g1).  
  - Clicking E (1) flipped E to 0 and affected F (right) and H (down).  
  - Clicking G (0) flipped G to 1 and affected H (right).  
- **g2**: Confirmed through steps involving C (g2) and A (g2).  
  - Clicking C (1) flipped C to 0 and affected B (left).  
  - Clicking A (0) flipped A to 1 (no left neighbor).  
- **g3**: No steps in the trajectory involve g3, so no evidence.  

---

#### **Unresolved Cases**

- The rules for **g3** cannot be determined from the provided trajectory.  
- The environment may have different rules for g3 that are not observable in the given steps.  
- Further experimental clicks on g3 cells are required to infer its behavior.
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

<trajectory_skill id="H20">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (clicked cell: g1)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Right neighbor** (e.g., F) and **down neighbor** (e.g., H) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **Right neighbor** and **down neighbor** are updated similarly to above.

**Supporting Evidence**:
- **Step 1**: Clicking E (g1, value 1) flips E to 0, F (right) from 1→0, and H (down) from 0→1.
- **Step 5**: Clicking G (g1, value 0) flips G to 1, and H (right) from 0→1.

---

#### **Glyph g2 (clicked cell: g2)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **Left neighbor** (e.g., G) and **up neighbor** (e.g., E) are updated based on their original value:
    - If the neighbor was **0**, it becomes **1**.
    - If the neighbor was **1**, it becomes **0**.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 3**: Clicking H (g2, value 1) flips H to 0, G (left) from 1→0, and E (up) from 0→1.
- **Step 4**: Clicking A (g2, value 0) flips A to 1, with no neighbor changes.

---

#### **Glyph g3 (clicked cell: g3)**
- **When clicked cell is 1**:
  - The clicked cell **flips to 0**.
  - **No neighbors** are affected.
- **When clicked cell is 0**:
  - The clicked cell **flips to 1**.
  - **No neighbors** are affected.

**Supporting Evidence**:
- **Step 2**: Clicking D (g3, value 1) flips D to 0, with no neighbor changes.

---

### Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).
2. **Check the clicked cell's value** (0 or 1) before the click.
3. **Apply the rule**:
   - For **g1**: Flip the clicked cell, then update right and down neighbors based on their original values.
   - For **g2**: Flip the clicked cell, then update left and up neighbors based on their original values.
   - For **g3**: Flip the clicked cell, with no neighbor changes.
4. **Simultaneously apply all changes** using the original board state before the click.

### Unresolved Cases
- The rules for **g1** when the clicked cell is 0 and neighbors are 1 (e.g., right neighbor = 1) are not explicitly tested in the provided trajectory.
- The behavior of **g2** when the clicked cell is 0 and neighbors are 1 is untested.
</trajectory_skill>