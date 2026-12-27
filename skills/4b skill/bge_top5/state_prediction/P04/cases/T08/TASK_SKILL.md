<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a **1**, the clicked cell **flips to 0**, and **no neighbors are changed**.
  - **Evidence**: Step 2 (click D, g1 on 1) resulted in D flipping to 0, with neighbors (A, G, E) unchanged.
  - **Application**: Clicking a g1 glyph on a 1 cell toggles it to 0 without affecting neighbors.

#### **Glyph g2**
- **Rule**: When clicked on a **0**, the clicked cell **flips to 1**, and the **right neighbor** flips from 1 to 0. Left and up neighbors remain unchanged.
  - **Evidence**:
    - Step 1 (click H, g2 on 0): H flipped to 1, right neighbor I (1→0), left neighbor G (1→1), up neighbor E (0→0).
    - Step 3 (click B, g2 on 0): B flipped to 1, right neighbor C (0→1), down neighbor E (0→0).
  - **Application**: Clicking a g2 glyph on a 0 cell toggles it to 1 and flips the right neighbor from 1 to 0. Left and up neighbors remain unchanged.

#### **Glyph g3**
- **Rule**: No observed data in the trajectory. Rules cannot be inferred from the provided attempts.
  - **Evidence**: The trajectory includes no clicks on g3 glyphs (A, C, E, F). The initial and goal states do not involve g3 transitions.
  - **Application**: Rules for g3 remain undetermined based on the given evidence.

---

### **Unresolved Cases**
- **Glyph g3**: No transitions or observations in the provided trajectory. Further attempts or data are required to infer its rules.
- **Boundary Behavior**: For glyphs near edges (e.g., H, D, B), the rules may differ due to clipped neighbors, but no explicit evidence is provided for such cases.

### **Summary**
- **g1**: Flips 1→0 on 1, no neighbor changes.
- **g2**: Flips 0→1 on 0, right neighbor 1→0.
- **g3**: No data available. Rules cannot be determined from the given trajectory.
</trajectory_skill>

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