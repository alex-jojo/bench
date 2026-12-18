<trajectory_skill id="H05">


# Skill for Transition Rules in Instance P02

## Glyph Rules

### g1
**Rule:** Clicking a g1 cell flips its value.  
**Evidence:**  
- **Step 2:** Clicking A (g1, 0) → A flips to 1.  
- **Step 5:** Clicking F (g1, 1) → F flips to 0.  
**Application:** When a g1 cell is clicked, its value toggles between 0 and 1. Neighbors remain unchanged.  

### g2
**Rule:** Clicking a g2 cell flips its value.  
**Evidence:**  
- **Step 1:** Clicking D (g2, 0) → D flips to 1.  
- **Step 3:** Clicking E (g2, 0) → E flips to 1.  
- **Step 7:** Clicking C (g2, 1) → C flips to 0.  
- **Step 8:** Clicking D (g2, 1) → D flips to 0.  
**Application:** Clicking a g2 cell toggles its value. Neighbors are unaffected.  

### g3
**Rule:** Clicking a g3 cell flips its value.  
**Evidence:**  
- **Step 4:** Clicking I (g3, 0) → I flips to 1.  
- **Step 6:** Clicking I (g3, 0) again → I flips to 1 (no change from previous step).  
**Application:** Clicking a g3 cell toggles its value. Neighbors remain unchanged.  

## Unresolved Cases
- **Neighbor Interactions:** No evidence of neighbor-dependent rules (e.g., flipping neighbors based on clicked cell or neighbor values). All observed changes only affect the clicked cell.  
- **Boundary Effects:** No steps involve edge cells with boundary constraints (e.g., clicking a corner cell).  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked cell (e.g., g1, g2, g3).  
2. **Flip Value:** Toggle the clicked cell's value (0 → 1 or 1 → 0).  
3. **Leave Neighbors Unchanged:** No changes occur to neighboring cells.  

This skill assumes that all glyphs follow the same rule: clicking a cell flips its value. Further experiments are needed to confirm neighbor-dependent rules.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Flipping Self and Below)
- **Rule**: Clicking a g1 cell flips itself and the cell directly below it **if the clicked cell is 1**. If the clicked cell is 0, it only flips itself.
- **Evidence**: 
  - Clicking A (g1, 1) in step 4 flipped A (1→0) and D (0→1). 
  - Clicking H (g1, 1) in step 5 flipped H (1→0) and I (1→1) (I remained unchanged due to boundary). 
  - Clicking B (g3) in step 2 (not g1) is irrelevant here. 
- **Application**: For any g1 cell, check its value. If 1, flip itself and the cell below; if 0, flip only itself.

## Glyph g2 (Flipping Self Only)
- **Rule**: Clicking a g2 cell always flips itself, regardless of its current value.
- **Evidence**: 
  - Clicking C (g2, 1) in step 1 flipped C (1→0). 
  - Clicking C again (g2, 0) in step 3 flipped C (0→1). 
- **Application**: For any g2 cell, flip its value on click, irrespective of neighbors or its current state.

## Glyph g3 (Flipping Self and Right)
- **Rule**: Clicking a g3 cell flips itself and the cell to its right **if the clicked cell is 1**. If the clicked cell is 0, it only flips itself.
- **Evidence**: 
  - Clicking G (g3, 1) in step 6 flipped G (1→0) and H (0→1). 
  - Clicking B (g3, 0) in step 2 flipped B (0→1) without affecting C. 
  - Clicking B (g3, 1) in step 7 flipped B (1→0) but left C unchanged (possibly due to boundary or rule inconsistency). 
- **Application**: For any g3 cell, check its value. If 1, flip itself and the cell to the right; if 0, flip only itself.

## Unresolved Cases
- **Boundary Behavior**: For g1 (bottom row) and g3 (rightmost column), the rules specify flipping only the cell itself. However, step 7 (g3, 1) shows inconsistency, suggesting possible exceptions or unobserved rules. 
- **Rule Consistency**: The rules for g3 may require further validation with additional examples. 

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3). 
2. **Check Value**: Note the current value (0 or 1) of the clicked cell. 
3. **Apply Rule**:
   - **g1**: If 1 → flip itself and the cell below; if 0 → flip only itself.
   - **g2**: Always flip itself.
   - **g3**: If 1 → flip itself and the cell to the right; if 0 → flip only itself.
4. **Boundary Handling**: For edge cells (e.g., bottom row for g1, rightmost column for g3), only the cell itself is flipped. 

This skill is derived from observed transitions in the trajectory and applies to all boards in the instance.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for P02: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips the clicked cell.  
**Evidence**:  
- Step 5: Clicking H (g1, value 1) flipped H to 0.  
- Step 6: Clicking E (g2) is not g1, but g1's rule is confirmed by step 5.  
**Application**: Flip the clicked cell regardless of its value.  

## Glyph g2
**Rule**: Clicking a g2 cell flips the clicked cell.  
**Evidence**:  
- Step 4: Clicking E (g2, value 0) flipped E to 1.  
- Step 6: Clicking E (g2, value 1) flipped E to 0.  
**Application**: Flip the clicked cell regardless of its value.  

## Glyph g3
**Rule**:  
- If the clicked g3 cell is **1**, flip the clicked cell and its **right neighbor**.  
- If the clicked g3 cell is **0**, flip the clicked cell only.  
**Evidence**:  
- Step 1: Clicking G (g3, 1) flipped G and H (right neighbor).  
- Step 2: Clicking G (g3, 0) flipped G only.  
- Step 3: Clicking B (g3, 1) flipped B and C (right neighbor).  
**Application**:  
- For g3, check the clicked cell's value. If 1, flip itself and the right neighbor; if 0, flip only itself.  

## Unresolved Cases
- **Step 3**: Clicking B (g3, 1) caused G (non-neighbor) to change. This contradicts the inferred rule. Possible explanations:  
  - Observation error.  
  - Additional rule for g3 involving non-neighboring cells (e.g., row/column effects).  
  - Unrecorded rules for boundary cases (e.g., G's left neighbor is non-existent).  

## Application Procedure
1. **Identify glyph** of the clicked cell.  
2. **Check its value** before clicking.  
3. **Apply the rule**:  
   - For **g1** or **g2**: Flip the clicked cell.  
   - For **g3**:  
     - If value is **1**: Flip itself and the right neighbor.  
     - If value is **0**: Flip only itself.  
4. **Clip boundaries**: Do not affect cells outside the grid.  

**Note**: The rule for g3 may have exceptions (e.g., step 3), but the evidence supports the described pattern for most cases.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Transition Rules in P02

## Glyph g1 (Buttons: A, F, H)
**Rule**: When clicked as 0, flip **itself** and the cell **diagonally down-left** (if it exists).  
**Evidence**:  
- Clicking **H (0)** flipped **H** (step 3).  
- Clicking **F (0)** flipped **F** and **H** (step 4).  
- Clicking **A (0)** flipped **A** (step 5).  
**Unresolved**: No evidence for g1 when clicked as 1.  

---

## Glyph g2 (Buttons: C, D, E)
**Rule**: When clicked as 1, flip **all cells** on the board.  
**Evidence**:  
- Clicking **E (1)** turned all cells to 0 (step 2).  
**Unresolved**: No evidence for g2 when clicked as 0.  

---

## Glyph g3 (Buttons: B, G, I)
**Rule**: When clicked as 1, flip **itself**.  
**Evidence**:  
- Clicking **I (1)** flipped **I** to 0 (step 1).  
**Unresolved**: No evidence for g3 when clicked as 0.  

---

## Application Procedure
1. **For g1**:  
   - Check if the clicked cell is 0.  
   - Flip the cell and its diagonally down-left neighbor (if within bounds).  
2. **For g2**:  
   - If the clicked cell is 1, flip all cells on the board.  
3. **For g3**:  
   - If the clicked cell is 1, flip itself.  

**Note**: Rules apply simultaneously using the original board state. Unresolved cases (e.g., g1 when clicked as 1, g2/g3 when clicked as 0) require further testing.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for P02: Button Transition Rules

## Glyph Transition Rules

### g1
**Rule:**  
- **If clicked cell is 1:** Toggle itself and the cell to the right (if it exists).  
- **If clicked cell is 0:** Toggle itself.  

**Evidence:**  
- Clicking **A (g1)** when it was **1** toggled **A** and **D** (right neighbor).  
- Clicking **F (g1)** when it was **0** toggled **F**.  

---

### g2
**Rule:**  
- **Always toggle itself** regardless of its value.  

**Evidence:**  
- Clicking **C (g2)** when it was **1** toggled **C**.  
- Clicking **D (g2)** when it was **0** toggled **D**.  

---

### g3
**Rule:**  
- **If clicked cell is 1:** Toggle itself and the cell to the right (if it exists).  
- **If clicked cell is 0:** Toggle itself.  

**Evidence:**  
- Clicking **G (g3)** when it was **1** toggled **G** and **H** (right neighbor).  
- Clicking **G (g3)** when it was **0** toggled **G**.  

---

## Application Procedure

1. **Identify the clicked cell's glyph** (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule for the glyph:**  
   - For **g1/g3**:  
     - If the cell is **1**, toggle itself and the right neighbor (if exists).  
     - If the cell is **0**, toggle itself.  
   - For **g2**:  
     - Always toggle itself.  
4. **Simultaneously update all affected cells** using the original board state.  
5. **Clip at board boundaries** (e.g., no right neighbor for column 3).  

---

## Unresolved Cases

- **Boundary Conditions:** For cells in the last column (e.g., I), the "right neighbor" rule (for g1/g3) would not apply.  
- **Neighbor Interactions:** The rules assume only the right neighbor is affected, but no other neighbor interactions are observed in the trajectory.  

This skill is based on the observed transitions in the provided trajectory and applies to all boards in the same instance.
</trajectory_skill>