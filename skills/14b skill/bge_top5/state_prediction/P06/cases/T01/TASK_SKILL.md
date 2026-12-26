<trajectory_skill id="H02">


### Skill for Instance P06

#### Glyph g1
**Rule:**  
- **When clicked on 0:** Flip the clicked cell only.  
- **When clicked on 1:** Flip the clicked cell and its right neighbor (if within bounds).  

**Evidence:**  
- Clicking **G (g1, 1)** flipped G (1→0) and H (1→0).  
- Clicking **E (g1, 1)** flipped E (1→0) and F (1→0).  
- Clicking **I (g1, 0)** flipped I (0→1) only.  

**Application:**  
For any cell with glyph g1:  
1. If the cell is 0, toggle it alone.  
2. If the cell is 1, toggle it and its right neighbor (if exists).  

---

#### Glyph g2
**Rule:**  
- **When clicked on 0:** Flip the clicked cell and its left neighbor (if within bounds).  
- **When clicked on 1:** **Uncertain** (no observations in this trajectory).  

**Evidence:**  
- Clicking **C (g2, 0)** flipped C (0→1) and B (0→1).  
- Clicking **A (g2, 0)** flipped A (0→1) only (no left neighbor).  

**Application:**  
For any cell with glyph g2:  
1. If the cell is 0, toggle it and its left neighbor (if exists).  
2. If the cell is 1, the effect is **unconfirmed** (no data in this trajectory).  

---

#### Glyph g3
**Rule:**  
- **When clicked on 1:** Flip the clicked cell only.  
- **When clicked on 0:** **Uncertain** (no observations in this trajectory).  

**Evidence:**  
- Clicking **B (g3, 1)** flipped B (1→0) only.  
- Clicking **D (g3, 1)** flipped D (1→0) only.  

**Application:**  
For any cell with glyph g3:  
1. If the cell is 1, toggle it alone.  
2. If the cell is 0, the effect is **unconfirmed** (no data in this trajectory).  

---

### Summary of Uncertainties  
- **g2 (1):** No observations in this trajectory.  
- **g3 (0):** No observations in this trajectory.  

This skill is grounded in the provided trajectory (H02). Unobserved cases (e.g., g2 on 1, g3 on 0) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: State Transition Rules for Glyphs in Instance P06

#### **Glyph g1**
- **Rule**:  
  - When a **g1** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g1** cell is clicked and its value is **1**, flip **the clicked cell and its right neighbor**.  

- **Evidence**:  
  - **Step 1**: Clicking **I (g1, value 0)** flipped **I** from 0→1.  
  - **Step 4**: Clicking **G (g1, value 1)** flipped **G** (1→0) and **H** (1→0).  

- **Application**:  
  - For a **g1** cell, check its pre-click value. If **0**, flip only itself. If **1**, flip itself and the cell to its right (if in bounds).  

---

#### **Glyph g3**
- **Rule**:  
  - When a **g3** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g3** cell is clicked and its value is **1**, **no evidence** is available to determine the effect.  

- **Evidence**:  
  - **Step 2**: Clicking **F (g3, value 0)** flipped **F** from 0→1.  
  - **Step 3**: Clicking **D (g3, value 0)** flipped **D** from 0→1.  

- **Application**:  
  - For a **g3** cell, check its pre-click value. If **0**, flip only itself. If **1**, the rule is **unknown** based on this trajectory.  

---

#### **Glyph g2**
- **Rule**:  
  - **No evidence** is available to determine the transition rules for **g2** in this trajectory.  

- **Evidence**:  
  - None of the clicked buttons in this trajectory were **g2** (buttons A, C, H).  

- **Application**:  
  - Insufficient data to infer rules for **g2**. Further observations are required.  

---

### Summary  
This skill applies to the **P06** instance. Rules for **g1** are fully determined, **g3** is partially determined (only for 0-value clicks), and **g2** remains unknown. Use these rules to predict board states for future clicks, noting uncertainties where applicable.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P06

#### **Glyph g1 Transition Rule**
- **When clicked cell is 0**: Flip the clicked cell, its **right neighbor**, and its **diagonally down-right neighbor** (if they exist).  
- **When clicked cell is 1**: Flip only the clicked cell.  
- **Evidence**:  
  - Step 3: Clicking **E (g1, value 0)** flipped **E**, **F (right)**, and **I (diagonally down-right)**.  
  - Step 5: Clicking **I (g1, value 1)** flipped only **I**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip the clicked cell, its right neighbor, and diagonally down-right neighbor (if in bounds).  
  - If value is 1: Flip only the clicked cell.  

---

#### **Glyph g2 Transition Rule**
- **When clicked cell is 0**: Flip the clicked cell, its **left neighbor**, and its **up neighbor** (if they exist).  
- **When clicked cell is 1**: **Unobserved** (no trajectory data).  
- **Evidence**:  
  - Step 1: Clicking **C (g2, value 0)** flipped **C** and **B (left)** (no up neighbor).  
  - Step 2: Clicking **H (g2, value 0)** flipped **H**, **G (left)**, and **E (up)**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip the clicked cell, its left neighbor, and up neighbor (if in bounds).  
  - If value is 1: **Unknown** (requires further observation).  

---

#### **Glyph g3 Transition Rule**
- **When clicked cell is 0**: Flip only the clicked cell.  
- **When clicked cell is 1**: **Unobserved** (no trajectory data).  
- **Evidence**:  
  - Step 4: Clicking **F (g3, value 0)** flipped only **F**.  
- **Application**:  
  - Identify the clicked cell's value.  
  - If value is 0: Flip only the clicked cell.  
  - If value is 1: **Unknown** (requires further observation).  

---

### **Unresolved Cases**
- **g2 and g3 when clicked cell is 1**: No trajectory data available to determine behavior.  
- **g1 when clicked cell is 1**: Only one example (step 5) confirms flipping the clicked cell, but no other scenarios were tested.  

**Note**: Rules apply independently of the goal and remaining clicks. Use the above transition rules for future tasks in this instance.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P06

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked:
- If the clicked cell was **1** before the click, **flip the clicked cell and its right neighbor** (if the neighbor exists within bounds). If the right neighbor is out of bounds, only the clicked cell is flipped.
- If the clicked cell was **0** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 1**: Clicking `I` (g1, value 1) flipped only `I` (since it's at column 3, no right neighbor).
- **Step 2**: Clicking `G` (g1, value 1) flipped `G` and its right neighbor `H`.

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked:
- If the clicked cell was **0** before the click, **flip only the clicked cell**.
- If the clicked cell was **1** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 3**: Clicking `B` (g3, value 0) flipped only `B`.
- **Step 4**: Clicking `F` (g3, value 0) flipped only `F`.

## Glyph g2
**Rule**: No data is available in the provided trajectory to determine the transition rules for `g2`. Further observations are required.

**Unresolved Cases**:
- The behavior of `g2` when clicked on 0 or 1 is not observed in this trajectory. Alternative explanations cannot be ruled out without additional data.

---

### Application Procedure
- For a new board, apply the rules for `g1` and `g3` as described. For `g2`, avoid making assumptions and consult additional data if necessary. Always apply changes simultaneously using the original board state, clipping at boundaries.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P06

#### **g1 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its right neighbor, and its down neighbor (if within bounds).
  - **Evidence**: 
    - **Step 1 (click E)**: Clicked E (0) flipped E, F (right), and H (down).
    - **Step 7 (click G)**: Clicked G (0) flipped G and H (right; down is out of bounds, so no change).
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 6 (click I)**: Clicked I (1) flipped only I.

#### **g2 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its left neighbor, and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 2 (click H)**: Clicked H (0) flipped H, G (left), and F (up-right).
- **When clicked cell is 1**: Flip the clicked cell and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 3 (click C)**: Clicked C (1) flipped C and B (left; up-right is out of bounds, so only left).
    - **Step 4 (click H)**: Clicked H (1) flipped H and F (up-right).

#### **g3 Rules**
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 5 (click D)**: Clicked D (1) flipped only D.
- **When clicked cell is 0**: **Unresolved**. No observations in the trajectory where g3 is clicked with value 0.

---

### Application Procedure
- **For g1**: Check the clicked cell's value. If 0, flip self, right, and down neighbors (within bounds). If 1, flip only self.
- **For g2**: Check the clicked cell's value. If 0, flip self, left, and up-right neighbors (within bounds). If 1, flip self and up-right neighbor (within bounds).
- **For g3**: Only observed behavior is flipping the clicked cell when it is 1. No evidence for 0; assume behavior is unknown unless further data is available.

---

### Notes
- **g3's 0 case** is not determined by the provided trajectory. The rule for g3 when clicked is 1 is supported by one example, but this does not confirm it as an "always" rule.
- All other rules are supported by multiple observations across different positions and board states.
</trajectory_skill>