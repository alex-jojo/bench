<trajectory_skill id="H01">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

---

## **Glyph g1 (g1)**  
**Rule:** Clicking a g1 cell flips its value.  
**Evidence:**  
- Step 3: Clicking I (g1, value 1) → I flips to 0.  
- Step 5: Clicking H (g1, value 1) → H flips to 0.  
**Applicability:** Applies to all g1 cells, regardless of their original value.  
**Unresolved:** No evidence for g1 cells with value 0.  

---

## **Glyph g2 (g2)**  
**Rule:** Clicking a g2 cell with value 0 flips the cell and the cell two rows below (diagonally down-right).  
**Evidence:**  
- Step 4: Clicking C (g2, value 0) → C flips to 1 and I (two rows below) flips to 0.  
**Applicability:** Applies when the clicked g2 cell has value 0.  
**Unresolved:** No evidence for g2 cells with value 1.  

---

## **Glyph g3 (g3)**  
**Rule:**  
- **If clicked cell is 1:** Flip the cell.  
- **If clicked cell is 0:** Flip the cell and the cell to the right (unless at the rightmost column).  
**Evidence:**  
- Step 1: Clicking E (g3, value 1) → E flips to 0.  
- Step 2: Clicking G (g3, value 0) → G flips to 1 (no other changes).  
- Step 7: Clicking D (g3, value 0) → D flips to 1 and E (right neighbor) flips to 0.  
**Applicability:** Applies to all g3 cells, with variations based on the clicked cell's value.  
**Unresolved:** Step 2 contradicts the "flip right neighbor" rule for g3 with value 0.  

---

## **Application Procedure**  
1. **For g1:** Flip the clicked cell.  
2. **For g2:** If the clicked cell is 0, flip it and the cell two rows below.  
3. **For g3:**  
   - If the clicked cell is 1, flip it.  
   - If the clicked cell is 0, flip it and the cell to the right (if within bounds).  

**Note:** Rules are inferred from the provided trajectory. Unresolved cases (e.g., g2 with value 1, g3 with value 0 in step 2) require further testing.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Instance P03

## Glyph Rules

### g1 (Buttons: B, H, I)
**Rule:** Clicking a g1 cell toggles its value.  
**Evidence:**  
- Clicking B (initially 0) changed it to 1 (step 1).  
- Clicking H (initially 0) would toggle to 1 if clicked.  
- Clicking I (initially 1) would toggle to 0 if clicked.  
**Application:** Toggle the clicked g1 cell. No neighbor effects observed in the trajectory.

### g2 (Buttons: A, C, F, G)
**Rule:** Clicking a g2 cell toggles its value.  
**Evidence:**  
- Clicking A (initially 1) changed it to 0 (step 8).  
- Clicking C (initially 0) would toggle to 1 if clicked.  
- Clicking F (initially 0) changed it to 1 (step 3).  
- Clicking G (initially 0) would toggle to 1 if clicked.  
**Application:** Toggle the clicked g2 cell. No neighbor effects observed in the trajectory.

### g3 (Buttons: D, E, G)
**Rule:** Clicking a g3 cell toggles its value.  
**Evidence:**  
- Clicking D (initially 1) changed it to 0 (step 2).  
- Clicking D (initially 0) changed it to 1 (step 5).  
- Clicking E (initially 1) changed it to 0 (step 4).  
**Application:** Toggle the clicked g3 cell. No neighbor effects observed in the trajectory.

## Unresolved Cases
- **Neighbor Effects:** The rules do not account for neighbor interactions, as no observed changes in neighbors were recorded in the trajectory. This could indicate either no neighbor effects or unobserved changes.  
- **Boundary Conditions:** The rules assume cells are toggled regardless of position, but untested cases (e.g., corner cells) may behave differently.  

## Application Procedure
1. Identify the glyph of the clicked cell.  
2. Toggle the cell's value (0 ↔ 1).  
3. Leave all other cells unchanged.  

**Note:** This skill assumes all glyphs follow the same toggle rule. Further testing is needed to confirm neighbor-dependent rules.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Transition Rules in P03 Instance

## Glyph Rules and Application

### **g1 Rule**
- **Effect**: Clicking a g1 cell **flips the cell itself**.
- **Applicability**: Always applies. No neighbor interaction.
- **Evidence**: Clicking H (g1) when it was 1 changed it to 0. No neighbor changes observed.
- **Boundary Handling**: If the cell is on the edge (e.g., A, B, D, E, G, H), only the cell is flipped.

### **g2 Rule**
- **Effect**: Clicking a g2 cell **flips the cell itself and its left neighbor** (if it exists).
- **Applicability**: Always applies. Left neighbor is flipped regardless of its value.
- **Evidence**: Clicking C (g2) when it was 1 flipped itself to 0 and left neighbor B (1) to 0. No other neighbor changes observed.
- **Boundary Handling**: If the cell is in column 1 (e.g., A, B), the left neighbor does not exist; only the cell is flipped. This scenario is untested in the provided data.

### **g3 Rule**
- **Effect**: Clicking a g3 cell **flips the cell itself**.
- **Applicability**: Always applies. No neighbor interaction.
- **Evidence**: Clicking D (g3) when it was 1 changed it to 0. Clicking G (g3) when it was 0 changed it to 1. No neighbor changes observed.
- **Boundary Handling**: If the cell is on the edge, only the cell is flipped.

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).
2. **Check the original state** of the clicked cell and its neighbors (if applicable).
3. **Apply the rule**:
   - For **g1** or **g3**: Flip the clicked cell.
   - For **g2**: Flip the clicked cell and its left neighbor (if it exists).
4. **Simultaneously update** all affected cells using the original board state before the click.
5. **Clip boundary interactions** (e.g., no left neighbor for column 1 cells).

## Uncertainties
- **g2 on column 1**: The rule assumes only the cell is flipped, but this case is untested in the provided data.
- **Neighbor interactions for g1/g3**: No evidence of neighbor effects, so rules are confirmed to apply only to the clicked cell.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell **and its right neighbor** if the clicked cell was **1**.  
**Evidence**:  
- In step 4, clicking **H** (g1, value 1) flipped **H** (to 0) and its right neighbor **I** (from 0 to 1).  
- No other neighbors (e.g., G or E) changed, suggesting the rule targets only the right neighbor.  
**Application**: When a g1 cell is clicked and its value is 1, flip itself and the cell to its right. If the cell is 0, no change occurs.  

---

## Glyph g2
**Rule**: Clicking a g2 cell flips the cell **if it was 0**.  
**Evidence**:  
- In step 2, clicking **A** (g2, value 0) flipped **A** (to 1).  
- No changes occurred in neighbors (B or D), indicating the rule applies only to the clicked cell.  
**Application**: When a g2 cell is clicked and its value is 0, flip it to 1. If the cell is 1, no change occurs.  

---

## Glyph g3
**Rule**: Clicking a g3 cell flips the cell **if it was 1**.  
**Evidence**:  
- In step 1, clicking **E** (g3, value 1) flipped **E** (to 0).  
- In step 3, clicking **D** (g3, value 1) flipped **D** (to 0).  
**Application**: When a g3 cell is clicked and its value is 1, flip it to 0. If the cell is 0, no change occurs.  

---

## Unresolved Cases
- **g1**: The rule assumes only the right neighbor is affected. If other neighbors (e.g., left, up, down) are involved, the evidence is insufficient.  
- **g2 and g3**: Rules are only defined for cells with value 0 or 1, respectively. Behavior for cells with value 1 (g2) or 0 (g3) remains untested.  

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the clicked cell's value** before the click.  
3. **Apply the rule** based on the glyph and value:  
   - For **g1**: If the cell is 1, flip itself and the right neighbor.  
   - For **g2**: If the cell is 0, flip it.  
   - For **g3**: If the cell is 1, flip it.  
4. **Simultaneously update** all affected cells using the original board state.  

This skill is derived from the provided trajectory and applies to all boards in the instance. Uncertainties exist for edge cases not observed in the data.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (Buttons B, H, I)
**Rule:** Clicking a g1 cell toggles itself and the cell to the right (same row) and the cell directly below (same column).  
- **Evidence:**  
  - Clicking **B (g1)** (initial value 1): Toggled B (1→0), C (1→0), and E (0→1).  
  - Clicking **H (g1)** (initial value 1): Toggled H (1→0) and I (0→1).  
  - Clicking **I (g1)** (initial value 1): Toggled I (1→0).  
  - **Uncertainty:** The first click also toggled E (down) and I (diagonally down-right), but this may be an edge case or an error in observation.  

**Application:**  
When clicking a g1 cell, toggle itself, the cell to the right, and the cell directly below. If the cell is at the edge (e.g., rightmost column or bottom row), clip boundaries and skip unaffected cells.

---

## Glyph g2 (Button A)
**Rule:** Clicking a g2 cell toggles itself.  
- **Evidence:**  
  - Clicking **A (g2)** (initial value 0): Toggled A (0→1).  
  - No other g2 clicks observed.  

**Application:**  
Clicking a g2 cell always toggles itself. No neighbor interactions.

---

## Glyph g3 (Buttons D, G)
**Rule:** Clicking a g3 cell toggles itself.  
- **Evidence:**  
  - Clicking **G (g3)** (initial value 1): Toggled G (1→0).  
  - Clicking **G (g3)** again (initial value 0): Toggled G (0→1).  
  - Clicking **D (g3)** (initial value 0): Toggled D (0→1).  

**Application:**  
Clicking a g3 cell always toggles itself. No neighbor interactions.

---

## Unresolved Cases
- **g1 Rule Ambiguity:** The first click on B (g1) toggled I (3,3), which is not a direct neighbor. This could indicate an untested rule or an observation error.  
- **Boundary Conditions:** No explicit tests for edge cases (e.g., clicking a corner cell with g1).  

## Application Procedure
1. **For g1:** Toggle the clicked cell, its right neighbor, and its directly below neighbor.  
2. **For g2 and g3:** Toggle only the clicked cell.  
3. **Boundary Handling:** Clip at board edges; unaffected cells remain unchanged.  

**Example Prediction:**  
If a new board has a g1 cell at (1,2) with value 1, clicking it would toggle (1,2), (1,3), and (2,2).
</trajectory_skill>