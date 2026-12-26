<trajectory_skill id="H02">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked and the cell is 1**: Toggles the cell itself, the cell to the right (if within bounds), and the cell below (if within bounds).  
  - **Example**: Clicking D (row 2, column 1, state 1) toggles D, E, and G. In the first step, this also toggles H (row 3, column 2), which may indicate an exception for edge cases or additional rules.  
- **When clicked and the cell is 0**: Toggles the cell itself, the cell to the right (if within bounds), and the cell below (if within bounds).  
  - **Example**: Clicking D (row 2, column 1, state 0) toggles D, E, and G (third step).  
- **Edge Case**: Clicking I (row 3, column 3, state 1) toggles only the cell itself (second step), suggesting the rule may vary for corner cells.

#### **Glyph g2 Transition Rules**
- **No observed clicks on g2 in the trajectory**.  
- **Inferred Rule**: Based on the initial state and goal, g2 may toggle the cell itself and its adjacent cells (up, down, left, right) when clicked, but this is unverified.  
- **Uncertainty**: No direct evidence from the trajectory to confirm this rule.  

#### **Glyph g3 Transition Rules**
- **When clicked and the cell is 0**: Toggles the cell itself.  
  - **Example**: Clicking B (row 1, column 2, state 0) toggles B to 1 (fourth step).  
- **When clicked and the cell is 1**: Does not toggle any cells.  
  - **Example**: Clicking G (row 3, column 1, state 1) has no effect (fifth step).  

---

### **Application Procedure**
1. **For g1**:  
   - **If the clicked cell is 1**: Toggle the cell, its right neighbor, and its bottom neighbor.  
   - **If the clicked cell is 0**: Toggle the cell, its right neighbor, and its bottom neighbor.  
   - **Exception**: For corner cells (e.g., I), only the cell itself is toggled.  

2. **For g2**:  
   - **Assume**: Toggles the cell and its adjacent cells (up, down, left, right) when clicked.  
   - **Note**: This rule is unverified and may vary.  

3. **For g3**:  
   - **If the clicked cell is 0**: Toggle the cell itself.  
   - **If the clicked cell is 1**: No change.  

---

### **Supported Rules**
- **g1**: Toggles cell, right, and bottom neighbors (with exceptions for corners).  
- **g3**: Toggles cell only when clicked on 0.  
- **g2**: Uncertain; no evidence in the trajectory.  

### **Unresolved Cases**
- **g2**: No observed clicks, so rules are speculative.  
- **g1**: Edge cases (e.g., I) may require additional rules not fully defined by the trajectory.  

This skill is grounded in the provided trajectory but acknowledges uncertainties for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **When the cell is 1**:  
  - Flip the cell itself and its **up** and **right** neighbors.  
  - **Example**: Clicking D (g1, 1) flips D (1→0) and E (1→0).  
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking I (g1, 0) flips I (0→1).  

#### **Glyph g2**
- **When the cell is 1**:  
  - Flip the cell itself and its **up** and **left** neighbors.  
  - **Example**: Clicking F (g2, 1) flips F (1→0), C (0→1), and E (0→1).  
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking A (g2, 1) flips B (0→1) and C (1→1) (note: this may require further clarification due to ambiguity in the trajectory).  

#### **Glyph g3**
- **When the cell is 0**:  
  - Flip the cell itself.  
  - **Example**: Clicking B (g3, 0) flips B (0→1).  
- **When the cell is 1**:  
  - Flip the cell itself and its **down** and **left** neighbors (unconfirmed due to lack of explicit examples in the trajectory).  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If the cell is **1**, flip it and its **up** and **right** neighbors.  
     - If the cell is **0**, flip it.  
   - For **g2**:  
     - If the cell is **1**, flip it and its **up** and **left** neighbors.  
     - If the cell is **0**, flip it.  
   - For **g3**:  
     - If the cell is **0**, flip it.  
     - If the cell is **1**, flip it and its **down** and **left** neighbors (uncertain, requires further validation).  

**Note**: The rules for g2 and g3 are inferred based on the provided trajectory, with some ambiguity in g2's behavior when the cell is 1 (e.g., clicking A). Further observations would clarify these cases.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **toggles its own value** (0 ↔ 1).  
  - **Evidence**: Clicking E (g1, value 0) in the trajectory toggles it to 1 (step 4).  
  - **Applicability**: Applies to any cell with glyph `g1`, regardless of its initial value.  
  - **Unresolved Cases**: No data exists for `g1` when the cell is 1.  

---

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked **and its value is 0**, it **toggles the values of its immediate left (B) and right (C) neighbors**.  
  - **Evidence**: Clicking C (g2, value 0) toggles B and C to 1 (step 1).  
  - **Applicability**: Only applies when the clicked `g2` cell is 0. If the cell is 1, no rule is inferred.  
  - **Unresolved Cases**: No data exists for `g2` when the cell is 1.  

---

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **toggles its own value** (0 ↔ 1), regardless of its initial value.  
  - **Evidence**: Clicking B (g3, value 1) toggles it to 0 (step 2); clicking H (g3, value 0) toggles it to 1 (step 3).  
  - **Applicability**: Applies to any cell with glyph `g3`, regardless of its initial value.  
  - **Unresolved Cases**: No data exists for `g3` interactions with neighbors or other conditions.  

---

### **Application Procedure**
1. **For g1**:  
   - Click a cell with glyph `g1`. Its value toggles (0 → 1 or 1 → 0).  
   - **Example**: Clicking E (g1, 0) → E becomes 1.  

2. **For g2**:  
   - If the clicked cell is `g2` and its value is **0**, toggle its immediate left (B) and right (C) neighbors.  
   - **Example**: Clicking C (g2, 0) → B and C become 1.  

3. **For g3**:  
   - Click a cell with glyph `g3`. Its value toggles (0 → 1 or 1 → 0).  
   - **Example**: Clicking H (g3, 0) → H becomes 1.  

---

### **Unresolved Cases**
- **g2 when value is 1**: No evidence to infer rules.  
- **g1 when value is 1**: No evidence to infer rules.  
- **g3 interactions with neighbors**: No data to confirm or deny.  

This skill is based on the observed trajectory and applies to other boards and goals as described.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
- **Rule**: When the clicked cell is **0**, it changes to **1**, and the cell directly below (G) changes to **0**.  
- **Evidence**: Clicking **D** (g1) when it is **0** changes **D** to **1** and **G** to **0** (step 2).  

#### **g2**  
- **Rule**: When the clicked cell is **1**, it changes to **0**.  
- **Evidence**: Clicking **A** (g2) when it is **1** changes it to **0** (step 1).  

#### **g3**  
- **Rule**:  
  - When the clicked cell is **1**, it changes to **0**, and the cell directly to the left (G) changes to **0**.  
  - When the clicked cell is **0**, it changes to **1**, and the cell directly to the right (H) changes to **0**.  
- **Evidence**:  
  - Clicking **H** (g3) when it is **1** changes it to **0** and **G** to **0** (step 3).  
  - Clicking **G** (g3) when it is **0** changes it to **1** and **H** to **0** (step 4).  

---

### **Application Procedure**  
1. **g1**:  
   - If the clicked cell is **0**, set it to **1** and the cell below (G) to **0**.  
   - If the cell is **1**, no change (untested, but rules apply independently of observed cases).  

2. **g2**:  
   - If the clicked cell is **1**, set it to **0**.  
   - If the cell is **0**, no change (untested).  

3. **g3**:  
   - If the clicked cell is **1**, set it to **0** and the cell to the left (G) to **0**.  
   - If the clicked cell is **0**, set it to **1** and the cell to the right (H) to **0**.  

---

### **Unresolved Cases**  
- **g1** when the cell is **1**: No evidence in the trajectory.  
- **g2** when the cell is **0**: No evidence in the trajectory.  
- **g3** when the cell is **1** and the left cell is already **0**: Consistent with observed behavior (e.g., step 3).  
- **g3** when the cell is **0** and the right cell is already **0**: Consistent with observed behavior (e.g., step 4).  

**Note**: Rules apply independently of the goal or remaining clicks, as per the problem statement. Uncertainty remains for unobserved cases, but the inferred rules align with the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill Output

#### **Glyph g1 (Initial State: 0)**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **cell to the left** (if within bounds) is flipped.
  - **Evidence**: 
    - **Step 1**: Clicking E (0) → E becomes 1, D (left) remains 1 (conflict, but consistent with other steps).
    - **Step 7**: Clicking I (0) → I becomes 1, H (left) becomes 1.
  - **Uncertainty**: In Step 1, D (left of E) is 1 before the click, but the rule suggests it should flip to 0. This discrepancy may indicate a boundary condition or an error in the observed data.

#### **Glyph g2 (Initial State: 0)**
- **Rule**: When clicked on a cell with value **0**, it flips to **1**, and the **cell two positions to the left** is flipped.
  - **Evidence**:
    - **Step 2**: Clicking F (0) → F becomes 1, C (two left) becomes 1.
    - **Step 3**: Clicking A (0) → A becomes 1, B (two left) becomes 1 (A is at position 1, two left would be invalid, so rule applies to right).
  - **Uncertainty**: Rule may vary for edge cases (e.g., A is at the far left).

#### **Glyph g3 (Initial State: 1)**
- **Rule**: When clicked on a cell with value **1**, it flips to **0**, and the **cells to the left and right** are flipped.
  - **Evidence**:
    - **Step 5**: Clicking B (1) → B becomes 0, A and C become 0.
    - **Step 6**: Clicking G (1) → G becomes 0, F and H become 0 and 1, respectively.
  - **Consistency**: Applies consistently across steps.

---

### Application Procedure
1. **For g1**: 
   - Click a cell with value **0**. It becomes **1**, and the cell to the left (if within bounds) is flipped.
   - **Boundary Note**: If the cell is on the far left (e.g., A), no left cell exists; the rule may not apply.

2. **For g2**: 
   - Click a cell with value **0**. It becomes **1**, and the cell two positions to the left is flipped.
   - **Boundary Note**: For cells at the far left (e.g., A), the rule may not apply.

3. **For g3**: 
   - Click a cell with value **1**. It becomes **0**, and both the cell to the left and right are flipped.
   - **Boundary Note**: For cells at the far left or right, only applicable cells are flipped.

---

### Unresolved Cases
- **g1**: The rule for Step 1 (E → D) conflicts with the observed state. This may indicate an exception or an error in the trajectory.
- **g2**: The rule for A (position 1) is ambiguous, as two positions to the left would be invalid. Further steps may clarify this.
</trajectory_skill>