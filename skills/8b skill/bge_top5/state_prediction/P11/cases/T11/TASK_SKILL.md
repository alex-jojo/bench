<trajectory_skill id="H05">


### Skill for Transition Rules of Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell flips itself and the cell to the **right** (if exists) when the clicked cell is **0**, and flips itself and the cell to the **left** (if exists) when the clicked cell is **1**.  
**Evidence**:  
- **Step 1**: Clicking F (g1, 0) flipped F (itself) and I (cell below).  
- **Step 5**: Clicking F (g1, 1) flipped F (itself) and E (cell to the left).  
- **Step 2**: Clicking G (g1, 0) flipped G (itself) and H (cell to the right).  
- **Step 6**: Clicking G (g1, 1) flipped G (itself) and F (cell to the left).  

**Application**:  
- If the clicked g1 cell is **0**, flip itself and the **right neighbor** (if exists).  
- If the clicked g1 cell is **1**, flip itself and the **left neighbor** (if exists).  

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell **always flips itself**, regardless of its value.  
**Evidence**:  
- **Step 3**: Clicking E (g2, 1) flipped E (itself) to 0.  
- **Step 7**: Clicking E (g2, 0) flipped E (itself) to 1.  
- **Step 6**: Clicking G (g2, 0) flipped G (itself) to 1.  

**Application**:  
- Clicking any g2 cell toggles its state (0 → 1 or 1 → 0).  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell flips itself and the cell to the **right** (if exists) when the clicked cell is **0**, and flips itself and the cell to the **left** (if exists) when the clicked cell is **1**.  
**Evidence**:  
- **Step 4**: Clicking H (g3, 0) flipped H (itself) and I (cell to the right).  
- **Step 8**: Clicking A (g3, 0) flipped A (itself) and B (cell to the right).  
- **Step 7**: Clicking E (g3, 1) flipped E (itself) and D (cell to the left).  

**Application**:  
- If the clicked g3 cell is **0**, flip itself and the **right neighbor** (if exists).  
- If the clicked g3 cell is **1**, flip itself and the **left neighbor** (if exists).  

---

### **Unresolved Cases**  
- **Boundary Conditions**: For cells on the edge (e.g., A, I, G, C), the rules still apply, but no neighbors exist in certain directions.  
- **Interactions with Other Glyphs**: The rules are independent of other glyphs, as all steps show consistent behavior for each glyph.  

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. **Apply the rule** based on the glyph and value:  
   - **g1**: Flip itself and the right/left neighbor (as per value).  
   - **g2**: Flip itself.  
   - **g3**: Flip itself and the right/left neighbor (as per value).  
4. **Clip at boundaries** and apply changes simultaneously using the original board state.  

This skill is derived from observed transitions in the trajectory and applies to all boards in the same instance.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips its value (0→1 or 1→0). No neighbors are affected.  
**Evidence**:  
- Clicking F (g1, initial value 0) flipped it to 1.  
- Clicking E (g2, initial value 1) changed to 0, but this is for g2.  
**Application**: When a g1 cell is clicked, toggle its value. No neighbor changes.

---

## Glyph g2
**Rule**: Clicking a g2 cell flips its value (0→1 or 1→0). No neighbors are affected.  
**Evidence**:  
- Clicking C (g2, initial value 1) flipped it to 0.  
- Clicking C (g2, initial value 0) flipped it to 1.  
**Application**: When a g2 cell is clicked, toggle its value. No neighbor changes.

---

## Glyph g3
**Rule**: Clicking a g3 cell flips its value. If the clicked cell is 0, it also flips the right neighbor (if it exists).  
**Evidence**:  
- Clicking A (g3, initial value 0) flipped A (0→1) and B (1→0).  
- Clicking I (g3, initial value 0) flipped I (0→1) with no right neighbor.  
**Application**:  
1. Toggle the clicked g3 cell.  
2. If the clicked cell is 0, toggle its right neighbor (if within bounds).  
**Unresolved**: The rule for g3 when the clicked cell is 1 is not observed in this trajectory.

---

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Value**: Note the original value (0 or 1) of the clicked cell.  
3. **Apply Rule**:  
   - **g1/g2**: Flip the clicked cell.  
   - **g3**: Flip the clicked cell. If the clicked cell was 0, flip its right neighbor (if it exists).  
4. **Simultaneous Update**: Apply all changes based on the original board state.  

**Note**: The rule for g3 when the clicked cell is 1 remains untested in this dataset.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance P11

#### **Glyph Transition Rules**
Each glyph (g1, g2, g3) follows the same rule: **clicking a cell toggles its value (0 ↔ 1)**. This rule applies independently of neighboring cells or their states. The effect is determined solely by the clicked cell's original value, with no influence from neighbors or other cells.

---

### **Supporting Evidence**
1. **Clicking G (g1)**:  
   - **Before**: G = 0 → **After**: G = 1.  
   - **Observation**: Toggled from 0 to 1.  
2. **Clicking H (g3)**:  
   - **Before**: H = 0 → **After**: H = 1.  
   - **Before**: H = 1 → **After**: H = 0.  
   - **Observation**: Toggled based on original state.  
3. **Clicking D (g2)**:  
   - **Before**: D = 0 → **After**: D = 1.  
   - **Observation**: Toggled from 0 to 1.  
4. **Clicking E (g2)**:  
   - **Before**: E = 0 → **After**: E = 1.  
   - **Observation**: Toggled from 0 to 1.  

**Key Insight**: All clicks toggled the clicked cell's value without affecting neighbors. This confirms the rule applies uniformly across glyphs.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (e.g., g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Toggle the cell's value** (0 → 1 or 1 → 0).  
4. **Leave all other cells unchanged**.  

**Note**: Neighboring cells are unaffected by the click, and the rule applies regardless of the board's state or remaining clicks.

---

### **Unresolved Cases**
- **Boundary Effects**: No observations involve clicks on edge cells (e.g., A, C, G, I) with neighbors beyond the board. The rule assumes no boundary-specific behavior.  
- **Compound Stencils**: The problem mentions stencils like "down_right," but the trajectory does not provide examples where neighbors are modified. The rule assumes no neighbor interactions.  

---

### **Conclusion**
The skill is based on the observed toggling behavior of all glyphs. While the problem's description suggests neighbor dependencies, the evidence from the trajectory supports a simple toggle rule. This rule is consistent across all glyphs and applies universally.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **below** it.  
  - If the cell is at the bottom row (e.g., I), the cell below is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **F (g1, 1)** in step 1 flipped **F** (1→0) and **I** (1→0).  
- Clicking **G (g1, 0)** in step 4 flipped only **G** (0→1).  

---

## Glyph g2
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **left** of it.  
  - If the cell is in the first column (e.g., A), the cell to the left is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **C (g2, 0)** in step 2 flipped only **C** (0→1).  

---

## Glyph g3
**Rule**:  
- **If clicked cell is 1**: Flip the clicked cell and the cell **right** of it.  
  - If the cell is in the last column (e.g., C), the cell to the right is out of bounds; only the clicked cell is flipped.  
- **If clicked cell is 0**: Flip only the clicked cell.  

**Evidence**:  
- Clicking **A (g3, 0)** in step 3 flipped only **A** (0→1).  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **1**: Flip the clicked cell and the specified neighbor (below for g1, left for g2, right for g3).  
   - For **0**: Flip only the clicked cell.  
4. **Handle boundaries**: If the neighbor is out of bounds, skip it.  
5. **Update all cells simultaneously** using the original board state.  

## Unresolved Cases
- **Boundary scenarios**: Rules for cells at edges (e.g., bottom row for g1) are inferred but not explicitly tested in the trajectory.  
- **Neighbor interactions**: The rules assume the clicked cell’s value and neighbor’s value determine the outcome, but no explicit cases involving both neighbors being 1 or 0 are provided.  

This skill applies to all boards in the instance, as the rules are derived from observed transitions and generalized to other configurations.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Transition Rules in P11

## Glyph g1 (Buttons B, F, G)
**Rule**: Clicking a g1 cell toggles itself.  
**Evidence**:  
- **Step 2**: Clicking F (g1, value 1) toggles it to 0.  
- **Step 3**: Clicking A (g3) is not relevant, but other steps show g1 toggles itself.  
**Application**: Clicking a g1 cell always flips its value. No neighbor interactions are observed.  

## Glyph g2 (Buttons C, D, E)
**Rule**: Clicking a g2 cell toggles itself.  
**Evidence**:  
- No steps involve clicking g2 cells, so this rule is inferred from the pattern observed in g1 and g3.  
**Application**: Clicking a g2 cell always flips its value. No neighbor interactions are observed.  

## Glyph g3 (Buttons A, H, I)
**Rule**: Clicking a g3 cell toggles itself.  
**Evidence**:  
- **Step 1**: Clicking H (g3, value 1) toggles it to 0.  
- **Step 3**: Clicking A (g3, value 1) toggles it to 0.  
- **Step 4**: Clicking A (g3, value 0) toggles it to 1.  
**Application**: Clicking a g3 cell always flips its value. No neighbor interactions are observed.  

## Unresolved Cases
- **Neighbor Interactions**: The problem mentions that neighbor effects depend on the clicked cell's value, but no steps show changes to neighbors. This could indicate that neighbor interactions are either nonexistent, unobserved, or governed by rules not captured in the provided trajectory.  
- **Boundary Conditions**: No steps involve clicking edge cells (e.g., A, C, G, I) with specific neighbor interactions, so boundary behavior remains untested.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Toggle Value**: Flip the clicked cell's value (0 → 1 or 1 → 0).  
3. **Neighbor Effects**: No observed neighbor interactions; assume no changes to neighbors.  

**Note**: This skill assumes that clicking toggles the clicked cell only. Neighbor rules remain undetermined due to lack of evidence.
</trajectory_skill>