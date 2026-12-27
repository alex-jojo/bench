<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph **g1** is clicked and its value is **0**, it **flips to 1** and **affects the right neighbor** (i.e., the cell to the right of the clicked cell).  
  - **Example**: Clicking **D** (g1, value 0) flips it to 1 and toggles **E** (right neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the rightmost column, the right neighbor is **clipped** (no change).

#### **Glyph g2**
- **Rule**: When a cell with glyph **g2** is clicked, its value **flips** (0→1 or 1→0), and:  
  - **If the cell is 1**, it **flips to 0** and **affects the right neighbor**.  
  - **If the cell is 0**, it **flips to 1** and **affects the left neighbor**.  
  - **Example**:  
    - Clicking **B** (g2, value 1) flips it to 0 and toggles **C** (right neighbor) from 0 to 1.  
    - Clicking **F** (g2, value 0) flips it to 1 and toggles **E** (left neighbor) from 0 to 1.  
  - **Boundary Behavior**: If the clicked cell is on the leftmost column, the left neighbor is **clipped** (no change).

#### **Glyph g3**
- **Rule**: When a cell with glyph **g3** is clicked and its value is **1**, it **flips to 0** and **affects the left and right neighbors** (i.e., the cells to the left and right of the clicked cell).  
  - **Example**:  
    - Clicking **E** (g3, value 1) flips it to 0 and toggles **D** (left neighbor) and **F** (right neighbor).  
    - If the left or right neighbor is out of bounds, it is **clipped** (no change).  
  - **Boundary Behavior**: If the clicked cell is on the leftmost or rightmost column, the respective neighbor is **clipped**.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1**: If value is 0 → flip to 1 and toggle right neighbor.  
   - **g2**: If value is 1 → flip to 0 and toggle right neighbor; if value is 0 → flip to 1 and toggle left neighbor.  
   - **g3**: If value is 1 → flip to 0 and toggle left and right neighbors.  
4. **Apply changes simultaneously** using the original board state (before the click).  
5. **Clip at boundaries** and **ignore out-of-bounds neighbors**.  

---

### **Supported Rules**
- **g1**: 0 → 1 (flip) + right neighbor toggle.  
- **g2**: 1 → 0 (flip) + right neighbor toggle; 0 → 1 (flip) + left neighbor toggle.  
- **g3**: 1 → 0 (flip) + left/right neighbor toggle.  

### **Unresolved Cases**
- The exact behavior of **g3** when the clicked cell is on the edge (e.g., **C** or **I**) is not fully confirmed by the trajectory. Further observations would be needed to refine the rule.  
- The interaction of **g2** with multiple neighbors (e.g., **H** in the third step) is not fully clarified.
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
# Skill for Instance P04

## Supported Rules

### g1
- **Action**: Click a cell with glyph g1.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking D (g1) changed from 1→0 with no neighbor changes.
  - Clicking F (g1) changed from 1→0 with no neighbor changes.
  - Clicking I (g1) changed from 1→0 with no neighbor changes.
  - Clicking D (g1) again changed from 0→1 with no neighbor changes.

### g2
- **Action**: Click a cell with glyph g2.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). **No neighbors are affected**.
- **Supporting Evidence**: 
  - Clicking H (g2) changed from 0→1 with no neighbor changes.
  - Clicking B (g2) changed from 1→0 with no neighbor changes.
  - Clicking F (g2) changed from 1→0 with no neighbor changes.

### g3
- **Action**: Click a cell with glyph g3.
- **Effect**: The clicked cell **flips** (0→1 or 1→0). The **down neighbor** also **flips** (0→1 or 1→0).
- **Supporting Evidence**: 
  - Clicking A (g3) changed from 0→1, and the down neighbor D (0→1) flipped.

## Unresolved Cases
- The rule for g3 is based on a single observed example (A → D flip). No other g3 clicks in the trajectory confirm this rule.
- The behavior of g1 and g2 is consistent across all observed clicks, but no further evidence is provided to distinguish them from each other.

## Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the rule**:
   - For g1 or g2: Flip the clicked cell.
   - For g3: Flip the clicked cell and its **down neighbor**.
4. **Apply changes simultaneously** using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill Output

**Supported Rules:**

For each glyph (g1, g2, g3), clicking a cell with that glyph **flips the cell's state** (0 becomes 1, 1 becomes 0). No neighbors are affected by the click. This rule applies regardless of the cell's original state (0 or 1) or the surrounding board configuration. 

**Evidence:**
- **g1**: Clicking D (0 → 1), then D (1 → 0), I (0 → 1). No neighbors changed in any step.
- **g2**: Clicking H (1 → 0), F (0 → 1), H (1 → 0). No neighbors changed in any step.
- **g3**: Clicking A (0 → 1), E (0 → 1). No neighbors changed in any step.

**Application Procedure:**
1. Identify the glyph of the clicked cell.
2. Flip its state (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, including neighbors.

**Unresolved Cases:**
- The problem states that "same glyph can affect neighbors differently based on the cell's state," but no such behavior is observed in the given trajectory. This suggests that the rules may be simpler than described, or that the trajectory does not cover all possible scenarios. Further data would be needed to confirm or refute this. 

**Citation:**
- Trajectory ID: H07. All steps in the trajectory confirm that clicking a cell with any glyph flips it, with no changes to neighbors.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**1. Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked, it **flips itself** (0 becomes 1 or vice versa).  
  - **Evidence**: Clicking cell **I** (glyph `g1`, value 1) in the fourth step changed it to 0.  
  - **Applicability**: This rule applies to any cell with glyph `g1` regardless of its value. If the cell is 0, it becomes 1; if 1, it becomes 0.  
  - **Uncertainty**: No other instances of `g1` being clicked are provided, so this rule is based on a single observation.  

**2. Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked:  
  - If the clicked cell is **1**, it **flips itself** and the cell to its **right** (same row).  
  - If the clicked cell is **0**, it **flips itself** and the cell to its **left** (same row).  
  - **Evidence**:  
    - Step 3: Clicking **B** (glyph `g2`, value 1) flipped **B** and **C** (right neighbor).  
    - Step 3: Clicking **B** (value 1) caused **B** to flip to 0 and **C** to flip to 0.  
  - **Applicability**: This rule applies to any cell with glyph `g2` in the same row.  
  - **Uncertainty**: No data for `g2` when clicked on a 0 cell is available, so this rule is inferred from one observation.  

**3. Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked:  
  - If the clicked cell is **0**, it **flips itself** and the cells to its **left** (same row) and **down** (same column).  
  - If the clicked cell is **1**, it **flips itself** and the cells to its **left** (same row) and **up** (same column).  
  - **Evidence**:  
    - Step 1: Clicking **C** (glyph `g3`, value 0) flipped **A**, **B**, and **C**. This suggests flipping the entire row (A, B, C) and the cell below (D).  
    - Step 2: Clicking **E** (glyph `g3`, value 0) flipped **D** and **E** (left and down).  
  - **Applicability**: This rule applies to any cell with glyph `g3` in the same row and column.  
  - **Uncertainty**: The rule for `g3` when the clicked cell is 1 is based on limited data (only one instance of a 1 being clicked).  

---

### **Application Procedure**  
To predict the board after a new click:  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule** for the glyph:  
   - **g1**: Flip the clicked cell.  
   - **g2**: If clicked cell is 1, flip itself and right neighbor; if 0, flip itself and left neighbor.  
   - **g3**: If clicked cell is 0, flip itself, left neighbor, and down neighbor; if 1, flip itself, left neighbor, and up neighbor.  
4. **Simultaneously update all affected cells** using the original board state before the click.  
5. **Clip at boundaries** (e.g., no cells beyond the grid).  

---

### **Unresolved Cases**  
- The rules for **g3** when the clicked cell is 1 are not fully confirmed due to limited data.  
- The rule for **g2** when the clicked cell is 0 is inferred from a single step and may not hold universally.  
- The rules for **g1** are based on a single observation and may not account for edge cases.  

This skill is grounded in the provided trajectory but acknowledges uncertainties due to limited data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1:**
- **When clicked cell is 0**:  
  - The clicked cell **flips** (0 → 1).  
  - No neighbors are affected.  
- **When clicked cell is 1**:  
  - The clicked cell **remains unchanged** (1 → 1).  
  - No neighbors are affected.  

**Glyph g2:**
- **When clicked cell is 0 or 1**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - No neighbors are affected.  

**Glyph g3:**
- **When clicked cell is 1**:  
  - The clicked cell **flips** (1 → 0).  
  - The **left neighbor** (e.g., D when clicking E) is **flipped** if it was 1 (1 → 0).  
  - The **down neighbor** (e.g., H when clicking E) remains unchanged.  
  - Other neighbors (e.g., right, up) are unaffected.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's state:  
   - **g1**:  
     - If clicked cell is 0 → flip it.  
     - If clicked cell is 1 → no change.  
   - **g2**:  
     - Flip the clicked cell regardless of its state.  
   - **g3**:  
     - Flip the clicked cell if it is 1.  
     - If the left neighbor exists and was 1, flip it to 0.  
     - Down neighbor remains unchanged.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

#### **Supported Rules and Uncertainties**

- **g1** rules are confirmed by steps where clicking D (g1, 0) flipped it and clicking D (g1, 1) left it unchanged.  
- **g2** rules are confirmed by steps where clicking F (g2, 1) flipped it and clicking B (g2, 0) flipped it.  
- **g3** rules are inferred from the third step (clicking E, g3, 1) flipping E and D, but **uncertain** for other neighbors (e.g., H).  

**Unresolved Cases**:  
- The exact neighbor behavior for g3 when clicked is 1 is not fully determined due to inconsistent outcomes in different positions.  
- The rule for g1 when clicked is 1 is based on a single observation (step 5), which may not generalize.  

This skill applies to the given instance and assumes the rules hold for other boards and goals.
</trajectory_skill>