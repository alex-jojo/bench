<trajectory_skill id="H01">


### Skill for Instance P01

#### **Glyph g1 (e.g., A, H)**
- **Rule**: Clicking a g1 cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected.  
- **Evidence**:  
  - Clicking **H** (g1, 0) → H becomes 1 (no neighbor changes).  
  - Clicking **A** (g1, 1) → A becomes 0 (no neighbor changes).  
- **Applicability**: Always applies to g1 cells, regardless of their original value.  
- **Unresolved**: No evidence for cases where g1 cells are clicked when their neighbors are 0 or 1.  

---

#### **Glyph g2 (e.g., E, F, G)**
- **Rule**: Clicking a g2 cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected.  
- **Evidence**:  
  - Clicking **E** (g2, 0) → E becomes 1 (no neighbor changes).  
- **Applicability**: Always applies to g2 cells, regardless of their original value.  
- **Unresolved**: No evidence for cases where g2 cells are clicked when their neighbors are 0 or 1.  

---

#### **Glyph g3 (e.g., B, D, C, F, etc.)**
- **Rule**: Clicking a g3 cell toggles its value. **If the clicked cell is 1**, it also toggles the cell to its **left** (if it exists).  
- **Evidence**:  
  - Clicking **B** (g3, 1) → B becomes 0 and **A** (left neighbor) becomes 1.  
  - Clicking **D** (g3, 1) → D becomes 0 (no left neighbor, so no effect on neighbors).  
- **Applicability**: Applies to g3 cells when the clicked cell is **1**. If the clicked cell is **0**, no neighbor changes are observed (no evidence for this case).  
- **Unresolved**: No evidence for g3 cells clicked when they are 0.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1** or **g2**: Toggle the clicked cell.  
   - For **g3**:  
     - Toggle the clicked cell.  
     - If the clicked cell was **1**, toggle the cell to its **left** (if it exists).  
4. **Ensure no chained clicks** or boundary clipping (e.g., left neighbor of column 1 is ignored).  

### **Unresolved Cases**
- **g3 when clicked as 0**: No evidence to determine neighbor behavior.  
- **g1/g2 with neighbor interactions**: No observed cases to infer neighbor rules.  

This skill is derived from the trajectory H01 and applies to the rules governing transitions in this instance.
</trajectory_skill>

<trajectory_skill id="H02">


# Skill for P01 Instance

## Glyph Transition Rules

### g1 Rule
**Rule**: Clicking a g1 cell flips its value.  
**Supporting Evidence**:  
- Clicking H (g1) changed H from 1 to 0 (Trajectory H02, Step 1).  
- Clicking A (g1) changed A from 0 to 1 (Trajectory H02, Step 2).  
- Clicking A (g1) again changed A from 1 to 0 (Trajectory H02, Step 6).  
**Application**: Flip the clicked cell regardless of its neighbors.  

### g2 Rule
**Rule**: Clicking a g2 cell flips its value.  
**Supporting Evidence**:  
- Clicking F (g2) changed F from 0 to 1 (Trajectory H02, Step 5).  
- Clicking G (g2) changed G from 0 to 1 (Trajectory H02, Step 7).  
**Application**: Flip the clicked cell regardless of its neighbors.  

### g3 Rule
**Rule**: Clicking a g3 cell flips its value and the value of its left neighbor (if it exists).  
**Supporting Evidence**:  
- Clicking B (g3) changed B from 0 to 1 and A from 0 to 1 (Trajectory H02, Step 3).  
- Clicking D (g3) changed D from 1 to 0 (no left neighbor, so only D flipped) (Trajectory H02, Step 4).  
**Application**: Flip the clicked cell and its left neighbor (if it exists).  

## Unresolved Cases
- **Boundary Cases for g3**: If a g3 cell is on the leftmost column (e.g., D), only the cell flips. This is explicitly handled by the rule.  
- **Neighbor Interactions**: The rules assume no chaining or additional neighbor interactions beyond the specified stencils.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Apply Rule**:  
   - For **g1** or **g2**, flip the clicked cell.  
   - For **g3**, flip the clicked cell and its left neighbor (if it exists).  
3. **Simultaneous Updates**: Apply all changes using the original board state before the click.  
4. **Boundary Handling**: Clip at board boundaries (e.g., no left neighbor for column 1).  

This skill is derived from the observed transitions in Trajectory H02 and applies universally to the instance's rules.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P01

## Glyph Transition Rules

### g1 (Buttons H, I)
**Rule**: Clicking a g1 cell flips its value. No neighbors are affected.  
**Evidence**:  
- Clicking **H** (initial value 1) flipped it to 0 (trajectory step 3).  
- Clicking **I** (initial value 0) flipped it to 1 (trajectory step 2).  
**Application**:  
- When a g1 cell is clicked, flip its value. No other cells are affected.  

---

### g2 (Button G)
**Rule**: Clicking a g2 cell flips its value. If the original value was **1**, the **right neighbor** flips. If the original value was **0**, no neighbors are affected.  
**Evidence**:  
- Clicking **G** (initial value 1) flipped it to 0 and caused its right neighbor **H** to flip from 0 to 1 (trajectory step 1).  
**Application**:  
- When a g2 cell is clicked:  
  - Flip its value.  
  - If it was **1**, flip the right neighbor.  
  - If it was **0**, no neighbors are affected.  
**Unresolved**: No data exists for g2 when clicked on **0**. The rule assumes no neighbor changes in this case.  

---

### g3 (Buttons B, C, D)
**Rule**: Clicking a g3 cell flips its value. No neighbors are affected.  
**Evidence**:  
- Clicking **D** (initial value 0) flipped it to 1 (trajectory step 4).  
- Clicking **C** (initial value 0) flipped it to 1 (trajectory step 5).  
**Application**:  
- When a g3 cell is clicked, flip its value. No other cells are affected.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1/g3**: Flip the clicked cell's value. No neighbors are affected.  
   - For **g2**:  
     - Flip the clicked cell's value.  
     - If the clicked cell was **1**, flip its **right neighbor**.  
     - If the clicked cell was **0**, no neighbors are affected.  
4. **Update the board** using the original state (no chained changes).  

**Note**: Rules apply simultaneously across all cells. Unresolved cases (e.g., g2 when clicked on 0) require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for P01 Instance

#### Glyph Transition Rules

**g1**  
- **Rule**: Clicking toggles the cell's value (0 → 1, 1 → 0). No neighbors are affected.  
- **Evidence**:  
  - Clicking **H** (g1, initially 0) toggles it to 1 (step 4).  
  - Clicking **I** (g1, initially 0) toggles it to 1 (step 3).  
  - No neighbor changes observed in these cases.  
- **Unresolved**: If a g1 cell is 1 and clicked, the rule implies it toggles to 0. No evidence confirms this, but the rule is consistent with the observed behavior.  

**g2**  
- **Rule**: Clicking toggles the cell's value (0 → 1, 1 → 0). No neighbors are affected.  
- **Evidence**:  
  - Clicking **G** (g2, initially 1) toggles it to 0 (step 1).  
  - No neighbor changes observed.  
- **Unresolved**: If a g2 cell is 0 and clicked, the rule implies it toggles to 1. No evidence confirms this, but the rule is consistent with the observed behavior.  

**g3**  
- **Rule**: Clicking toggles the cell's value and the **left neighbor's value**. If the cell is on the leftmost column, only the cell is toggled.  
- **Evidence**:  
  - Clicking **C** (g3, initially 1) toggles it to 0 and its left neighbor **B** (initially 1) to 0 (step 2).  
  - Clicking **C** (g3, initially 1) also toggles its left neighbor **B** (initially 1) to 0.  
- **Unresolved**: If a g3 cell is 0 and clicked, the rule implies it toggles the cell and its left neighbor. No evidence confirms this, but the rule is consistent with the observed behavior.  

---

#### Application Procedure

1. **Identify the glyph** of the clicked button (e.g., g1, g2, or g3).  
2. **Check the cell's value** before the click:  
   - For **g1** or **g2**: Toggle the cell's value. No neighbor changes.  
   - For **g3**: Toggle the cell's value and the **left neighbor's value** (if the cell is not on the leftmost column).  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries**: If a cell has no left neighbor (e.g., column 1), only toggle the cell.  

---

#### Unresolved Cases

- **g1/g2**: The rule assumes toggling for both 0 and 1, but no explicit examples of a g1/g2 cell being 0 and clicked are provided.  
- **g3**: The rule assumes toggling of the left neighbor for both 0 and 1, but no explicit examples of a g3 cell being 0 and clicked are provided.  

This skill is derived from the observed trajectory and applies to the given instance. It may not account for all possible scenarios but is consistent with the evidence provided.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for P01

## Glyph Rules

### g1
**Rule**: Clicking a g1 cell toggles it.  
**Evidence**:  
- Clicking A (g1, 0) toggled it to 1 (step 5).  
- Clicking H (g1, 0) toggled it to 1 (step 6).  
- Clicking I (g1, 1) toggled it to 0 (step 2).  
**Application**: Always toggle the clicked g1 cell. No neighbors are affected.  

### g2
**Rule**: Clicking a g2 cell toggles it.  
**Evidence**:  
- Clicking E (g2, 0) toggled it to 1 (step 1).  
**Application**: Always toggle the clicked g2 cell. No neighbors are affected.  

### g3
**Rule**: Clicking a g3 cell toggles it.  
**Evidence**:  
- Clicking B (g3, 0) toggled it to 1 (step 3).  
- Clicking D (g3, 1) toggled it to 0 (step 7).  
**Application**: Always toggle the clicked g3 cell. No neighbors are affected.  

## Unresolved Cases
- **Neighbor Effects**: The rules do not specify neighbor interactions, as no steps show changes to adjacent cells. This could be due to the absence of relevant data or the rules inherently not affecting neighbors.  
- **Glyph Differentiation**: The rules for g1, g2, and g3 are identical (toggling the clicked cell), contradicting the problem's note about glyph-specific rules. This may indicate a limitation in the provided data or a misinterpretation of the rules.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Toggle Cell**: Flip the clicked cell's value (0 → 1 or 1 → 0).  
3. **No Neighbor Changes**: Leave all other cells unchanged.  

This skill is based on the observed toggling behavior of all glyphs and assumes no neighbor interactions, as no evidence of such effects was found in the trajectory.
</trajectory_skill>