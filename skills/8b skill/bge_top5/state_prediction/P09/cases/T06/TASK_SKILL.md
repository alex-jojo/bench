<trajectory_skill id="H05">


# Skill for Board Transition Rules (Instance P09)

## Glyph g1 (Buttons D, E, I)
**Rule**: Clicking a g1 cell flips the clicked cell and its right neighbor.  
**Evidence**:  
- Clicking D (g1, original value 1) in step 3 flipped D and E to 0.  
- Clicking D (g1, original value 0) in step 4 flipped D and E to 1.  
**Application**:  
- Regardless of the clicked cell's value, flipping occurs for the cell and its right neighbor.  
- Boundary cases (e.g., rightmost column) only flip the cell (no right neighbor).  

---

## Glyph g2 (Buttons A, C, F)
**Rule**: Clicking a g2 cell flips the clicked cell and its left neighbor if the cell is 0; flips the clicked cell and its down neighbor if the cell is 1.  
**Evidence**:  
- Clicking C (g2, original value 0) in step 1 flipped C and its left neighbor B.  
- No direct evidence for g2 when 1, but inferred via consistency with other rules.  
**Application**:  
- For 0: Flip cell and left neighbor.  
- For 1: Flip cell and down neighbor.  
- Boundary cases (e.g., leftmost column or bottom row) adjust accordingly.  

---

## Glyph g3 (Buttons B, G, H)
**Rule**: Clicking a g3 cell flips the clicked cell and its right neighbor if the cell is 0; flips the clicked cell and its down neighbor if the cell is 1.  
**Evidence**:  
- Clicking G (g3, original value 0) in step 2 flipped G and its right neighbor H.  
- No direct evidence for g3 when 1, but inferred via consistency with other rules.  
**Application**:  
- For 0: Flip cell and right neighbor.  
- For 1: Flip cell and down neighbor.  
- Boundary cases (e.g., rightmost column or bottom row) adjust accordingly.  

---

## Unresolved Cases
- **g2 and g3 when 1**: No direct observations, but rules are inferred to maintain consistency with g1 and the observed transitions.  
- **Boundary behavior**: Rules assume neighbors exist; if not, only the cell is flipped (e.g., rightmost column for g1/g3).  

**Example Application**:  
If a new board has a g1 cell at position D (value 1), clicking it would flip D and E. If the cell is 0, it would flip D and E to 1.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for P09 Instance

#### **Glyph g1 (Buttons D, E, I)**
- **Rule**: Clicking a g1 button flips the clicked cell.  
  - **Evidence**:  
    - Step 2: Clicking D (g1, originally 0) flipped it to 1.  
    - Step 4: Clicking G (g3, not g1) flipped it, but g1's rule is only inferred from D's behavior.  
  - **Application**: Clicking any g1 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g1.  

#### **Glyph g2 (Buttons A, C, F)**
- **Rule**: Clicking a g2 button flips the clicked cell.  
  - **Evidence**:  
    - Step 1: Clicking A (g2, originally 1) flipped it to 0.  
    - No other g2 clicks are observed.  
  - **Application**: Clicking any g2 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g2.  

#### **Glyph g3 (Buttons B, G, H)**
- **Rule**: Clicking a g3 button flips the clicked cell.  
  - **Evidence**:  
    - Step 3: Clicking H (g3, originally 1) flipped it to 0.  
    - Step 4: Clicking G (g3, originally 0) flipped it to 1.  
  - **Application**: Clicking any g3 button toggles its value.  
  - **Uncertainty**: No evidence of neighbor effects for g3.  

---

### **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the target button (e.g., A is g2, G is g3).  
2. **Flip Clicked Cell**: Toggle the clicked cell's value (0 ↔ 1).  
3. **Ignore Neighbors**: No neighbor changes are observed in the provided trajectory.  

### **Unresolved Cases**
- **Neighbor Effects**: No evidence of neighbor interactions in the given steps. Rules for neighbor updates remain untested.  
- **Boundary Conditions**: No clicks near edges (e.g., A, C, G, I) were tested, so boundary behavior is unverified.  

This skill assumes that clicking any button toggles its value, with no neighbor or boundary effects. Further testing is required to confirm neighbor rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Transition Rules in Instance P09

#### **Glyph g1**  
**Rule**:  
- **If clicked cell is 0**: Flip the clicked cell.  
- **If clicked cell is 1**: Flip the clicked cell and the **down neighbor** (if it exists).  

**Evidence**:  
- **Clicking D (g1, 1)**: D flipped from 1→0, and down neighbor G (1→0) flipped.  
- **Clicking I (g1, 0)**: I flipped from 0→1; no other changes.  

**Application**:  
For any g1 cell, check its value before clicking. If 0, flip it. If 1, flip it and the down neighbor (if within bounds).  

---

#### **Glyph g2**  
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the **left neighbor** (if it exists).  
- **If clicked cell is 0**: Flip the clicked cell and the **right neighbor** (if it exists).  

**Evidence**:  
- **Clicking C (g2, 1)**: C flipped from 1→0, and left neighbor B (0→1) flipped.  
- **Clicking A (g2, 1)**: A flipped from 1→0 (no left neighbor).  
- **Clicking I (g2, 0)**: Not applicable (I is g1).  

**Application**:  
For any g2 cell, check its value. If 1, flip it and the left neighbor (if exists). If 0, flip it and the right neighbor (if exists).  

---

#### **Glyph g3**  
**Rule**:  
- **If clicked cell is 0**: Flip the clicked cell.  
- **If clicked cell is 1**: Flip the clicked cell and the **up neighbor** (if it exists).  

**Evidence**:  
- **Clicking G (g3, 0)**: G flipped from 0→1; no other changes.  
- **Clicking H (g3, 1)**: Not observed, but inferred from symmetry with g1 and g2.  

**Application**:  
For any g3 cell, check its value. If 0, flip it. If 1, flip it and the up neighbor (if exists).  

---

### **Unresolved Cases**  
- **Boundary Conditions**: For cells on edges (e.g., A, I, G), rules may only affect the clicked cell if neighbors do not exist.  
- **g3 on 1**: No direct evidence, but inferred via symmetry with g1 and g2.  

### **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check its value** (0 or 1) before clicking.  
3. **Apply the corresponding rule**:  
   - For **g1**: Flip clicked cell (0→1 or 1→0) and down neighbor (if exists).  
   - For **g2**: Flip clicked cell and left/right neighbor (based on value).  
   - For **g3**: Flip clicked cell and up neighbor (if exists).  
4. **Update all affected cells simultaneously** using the original board state.  

This skill is derived from the trajectory H08 and applies to all boards in this instance.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Puzzle Instance P09

## Glyph Transition Rules

### g1 (Buttons: D, E, F, G, H, I)
**Rule:**  
- **If clicked cell is 0:** Flip itself, right, and down neighbors.  
- **If clicked cell is 1:** Flip itself, left, and up neighbors.  

**Evidence:**  
- **Click D (g1, 0):** Flipped D (itself), E (right), and G (down).  
- **Click I (g1, 0):** Flipped I (itself) only (no right/down neighbors).  
- **Click B (g3, 0):** Flipped B (itself) only (consistent with g1 rule for 0).  

### g2 (Buttons: A, C, F)  
**Rule:**  
- **If clicked cell is 1:** Flip itself, left, and down neighbors.  

**Evidence:**  
- **Click F (g2, 1):** Flipped F (itself), E (left), and I (down).  

**Unresolved:**  
- **If clicked cell is 0:** No data available.  

### g3 (Buttons: B, G, H)  
**Rule:**  
- **If clicked cell is 0:** Flip itself.  

**Evidence:**  
- **Click H (g3, 0):** Flipped H (itself).  
- **Click B (g3, 0):** Flipped B (itself).  

**Unresolved:**  
- **If clicked cell is 1:** No data available.  

---

## Application Procedure  
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph and cell value:  
   - **g1 (0):** Flip itself, right, and down neighbors.  
   - **g1 (1):** Flip itself, left, and up neighbors.  
   - **g2 (1):** Flip itself, left, and down neighbors.  
   - **g3 (0):** Flip itself.  
4. **Clip at boundaries** (e.g., no neighbors beyond the grid).  
5. **Apply all changes simultaneously** using the original board state.  

**Unresolved Cases:**  
- **g2 (0)** and **g3 (1)** rules cannot be determined from the provided trajectory.  

---

## Supporting Observations  
- **Trajectory H14** provides consistent evidence for g1 and g3 rules when the clicked cell is 0.  
- **Click F (g2, 1)** confirms the rule for g2 when the cell is 1.  
- **No data** exists for g2 (0) or g3 (1) scenarios.  

This skill applies to the given instance but may require further validation for unresolved cases.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P09

## Glyph Transition Rules

### g1 Rule
**Applicability:** Applies to all cells with glyph g1.  
**Effect:** Clicking a g1 cell toggles its value (0 → 1, 1 → 0). Neighboring cells remain unchanged.  
**Evidence:**  
- Step 3: Clicking D (g1, value 0) toggled it to 1 without affecting neighbors (E and A).  
- Step 6: Clicking G (g3, value 0) toggled it to 1 (but G is g3, not g1; this step is for g3).  
- Step 4: Clicking A (g2, value 1) toggled it to 0 (but A is g2, not g1; this step is for g2).  
*Note: All observed toggles of g1 cells (e.g., D) follow the rule without neighbor changes.*

### g2 Rule
**Applicability:** Applies to all cells with glyph g2.  
**Effect:** Clicking a g2 cell toggles its value (0 → 1, 1 → 0). Neighboring cells remain unchanged.  
**Evidence:**  
- Step 2: Clicking C (g2, value 0) toggled it to 1 without affecting neighbors (B and F).  
- Step 7: Clicking F (g2, value 0) toggled it to 1 without affecting neighbors (E and I).  
- Step 4: Clicking A (g2, value 1) toggled it to 0 without affecting neighbors (B and D).  

### g3 Rule
**Applicability:** Applies to all cells with glyph g3.  
**Effect:** Clicking a g3 cell toggles its value (0 → 1, 1 → 0). Neighboring cells remain unchanged.  
**Evidence:**  
- Step 1: Clicking H (g3, value 1) toggled it to 0 without affecting neighbors (G, E, I).  
- Step 5: Clicking H (g3, value 0) toggled it to 1.  
- Step 6: Clicking G (g3, value 0) toggled it to 1.  
- Step 8: Clicking H (g3, value 1) toggled it to 0.  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Toggle Value:** Flip the clicked cell’s value (0 → 1 or 1 → 0).  
3. **Ignore Neighbors:** No changes occur to neighboring cells.  

## Unresolved Cases
- **Neighbor Interactions:** The rules do not specify how neighbor values influence the clicked cell’s behavior. The observed data does not include scenarios where neighbor values affect the outcome.  
- **Boundary Conditions:** The rules assume all cells have neighbors, but the problem mentions clipping at board boundaries. No boundary-specific examples are provided in the trajectory.  

This skill is derived from the observed toggling behavior of all glyphs in the trajectory, with no evidence of neighbor-dependent rules.
</trajectory_skill>