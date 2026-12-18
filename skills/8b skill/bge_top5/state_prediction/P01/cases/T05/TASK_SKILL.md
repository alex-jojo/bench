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

<trajectory_skill id="H03">


# Skill for P01

## Glyph g1
**Rule**: Clicking a g1 button when it is 0 flips itself. If the button is 1, no change (untested).  
**Evidence**:  
- Clicking A (g1, 0) flipped it to 1.  
- No data for g1 when clicked and it is 1.  

**Application**:  
- If a g1 button is 0, flip it.  
- If it is 1, no action.  

---

## Glyph g2
**Rule**: Clicking a g2 button when it is 0 flips itself. If the button is 1, no change (untested).  
**Evidence**:  
- Clicking E (g2, 0) flipped it to 1.  
- No data for g2 when clicked and it is 1.  

**Application**:  
- If a g2 button is 0, flip it.  
- If it is 1, no action.  

---

## Glyph g3
**Rule**: Clicking a g3 button when it is 1 flips itself and the left neighbor (if exists). If the button is 0, no change (untested).  
**Evidence**:  
- Clicking D (g3, 1) flipped itself to 0 (no left neighbor).  
- Clicking C (g3, 1) flipped itself and the left neighbor (B) to 0.  
- No data for g3 when clicked and it is 0.  

**Application**:  
- If a g3 button is 1, flip itself and the left neighbor (if within bounds).  
- If it is 0, no action.  

---

## Unresolved Cases
- **g1/g2 when clicked and 1**: No observed transitions to infer rules.  
- **g3 when clicked and 0**: No observed transitions to infer rules.  
- **Boundary conditions for g3**: Only tested left neighbor; other neighbors (e.g., right, up, down) not evaluated.  

**Note**: Rules apply simultaneously using the original board state. Chained clicks and boundary clipping are enforced.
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