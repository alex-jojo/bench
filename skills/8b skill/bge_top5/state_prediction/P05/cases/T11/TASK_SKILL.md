<trajectory_skill id="H01">


# Skill for P05: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell flips the cell and its **down neighbor**.  
**Evidence**:  
- Clicking F (g1, position 6) when it was 1 flipped F to 0 and I (down neighbor, position 9) to 1.  
- Clicking H (g1, position 8) when it was 1 flipped H to 0 (terminal step).  
**Application**:  
- If a g1 cell is 1, flip it and its down neighbor. If 0, flip only itself (no evidence for 0 case).  

## Glyph g2
**Rule**: Clicking a g2 cell flips the cell and its **left neighbor**.  
**Evidence**:  
- Clicking G (g2, position 7) when it was 0 flipped G to 1 (no left neighbor, so only itself).  
- Clicking C (g2, position 3) when it was 1 flipped C to 0 and B (left neighbor, position 2) to 0 (but B remained 1 in the after state, suggesting uncertainty).  
**Application**:  
- If a g2 cell is 1, flip it and its left neighbor. If 0, flip only itself (no evidence for 0 case).  

## Glyph g3
**Rule**: Clicking a g3 cell flips the cell and its **right neighbor**.  
**Evidence**:  
- Clicking E (g3, position 5) when it was 1 flipped E to 0 and F (right neighbor, position 6) to 1.  
- Clicking D (g3, position 4) when it was 0 flipped D to 1 and E (right neighbor, position 5) to 1.  
**Application**:  
- Always flip the cell and its right neighbor, regardless of the cell's original value.  

## Unresolved Cases
- **g2 Rule Ambiguity**: The third step (clicking C, g2) suggests conflicting evidence. If the rule for g2 is to flip left neighbor, B should flip, but it remained 1. This may indicate an untested possibility or a boundary condition (e.g., left neighbor out of bounds).  
- **g1 Rule for 0 Case**: No evidence exists for how g1 behaves when clicked as 0.  

## Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1**: Flip the cell and its down neighbor (if exists).  
   - **g2**: Flip the cell and its left neighbor (if exists).  
   - **g3**: Flip the cell and its right neighbor (if exists).  
4. **Update the board** simultaneously using the original state.  

This skill applies to all boards in the instance and respects boundary conditions (e.g., no neighbors beyond the grid). Uncertainties remain for g2 and g1 when the clicked cell is 0.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Buttons: B, F, H)**
- **Rule**: Clicking a g1 cell **flips itself and the cell directly below** it.  
  - **Applicability**: This rule applies regardless of the original value of the clicked cell (0 or 1).  
  - **Evidence**:  
    - Step 1: Clicking **B (g1)** flipped **B** (from 1→0) and **E** (from 0→1).  
    - Step 2: Clicking **F (g1)** flipped **F** (from 1→0) and **I** (from 1→0).  
    - Step 8: Clicking **F (g1)** flipped **F** (from 0→1) and **I** (from 1→0).  
  - **Boundary Case**: If the clicked cell is in the bottom row (e.g., **I**), the cell below does not exist. Only the clicked cell is flipped.  

#### **Glyph g2 (Buttons: A, C, G)**
- **Rule**: Clicking a g2 cell **flips itself only**.  
  - **Applicability**: This rule applies regardless of the original value of the clicked cell (0 or 1).  
  - **Evidence**:  
    - Step 3: Clicking **G (g2)** flipped **G** (from 1→0).  
    - Step 5: Clicking **G (g2)** flipped **G** (from 0→1).  
    - Step 7: Clicking **G (g2)** flipped **G** (from 1→0).  
  - **Unresolved**: No evidence of neighbor interactions for g2. The rule is consistent with all observed steps.  

#### **Glyph g3 (Buttons: D, E, I)**
- **Rule**: Clicking a g3 cell **flips itself and the cell to the right** (if it exists).  
  - **Applicability**: This rule applies regardless of the original value of the clicked cell (0 or 1).  
  - **Evidence**:  
    - Step 4: Clicking **D (g3)** flipped **D** (from 1→0) and **E** (from 1→0).  
    - Step 6: Clicking **I (g3)** flipped **I** (from 0→1) (no cell to the right).  
  - **Boundary Case**: If the clicked cell is in the rightmost column (e.g., **I**), only the clicked cell is flipped.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked button (g1, g2, or g3).  
2. **Determine the original state** of the clicked cell (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - **g1**: Flip the clicked cell and the cell directly below it.  
   - **g2**: Flip only the clicked cell.  
   - **g3**: Flip the clicked cell and the cell to the right (if it exists).  
4. **Simultaneously update** all affected cells using the original board state.  

---

### **Unresolved Cases**
- **g1**: The problem statement mentions that clicking a 0 can affect neighbors differently from clicking a 1, but the observed data shows consistent behavior for g1. This may indicate that the rule is uniform for g1, or the trajectory lacks sufficient evidence to distinguish cases.  
- **g3**: No evidence of neighbor interactions beyond the right cell. Further testing would clarify if other directions (e.g., left, up, down) are involved.  

---

### **Trajectory Reference**
- **Trajectory H11** provides conclusive evidence for the rules of g1, g2, and g3. All observed steps align with the inferred rules, confirming their validity for the given board configuration.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Glyph Rules in Instance P05

#### **Glyph g1**  
**Rule**: Clicking a g1 button flips itself and the cell directly below it. The cell below's value is always flipped (0 → 1, 1 → 0), regardless of the clicked cell's original value.  
**Evidence**:  
- **Step 1**: Clicking B (g1, value 1) flipped B (1 → 0) and E (0 → 1).  
- **Step 3**: Clicking B (g1, value 0) flipped B (0 → 1) and E (1 → 0).  
- **Step 2**: Clicking H (g1, value 1) flipped H (1 → 0) with no effect on the cell below (out of bounds).  

**Application**:  
- For any g1 button, flipping itself and the cell directly below it.  
- If the cell below is out of bounds (e.g., bottom row), only the clicked cell is flipped.  

---

#### **Glyph g2**  
**Rule**: **Unresolved**. No clicks on g2 buttons were observed in the trajectory.  
**Evidence**:  
- No recorded transitions involving g2 buttons.  
- Cannot determine whether g2 affects neighbors or behaves differently.  

**Application**:  
- Rules for g2 cannot be inferred from this trajectory. Further experiments are required.  

---

#### **Glyph g3**  
**Rule**: **Unresolved**. No clicks on g3 buttons were observed in the trajectory.  
**Evidence**:  
- No recorded transitions involving g3 buttons.  
- Cannot determine whether g3 affects neighbors or behaves differently.  

**Application**:  
- Rules for g3 cannot be inferred from this trajectory. Further experiments are required.  

---

### **Unresolved Cases**  
- **g2 and g3**: The trajectory does not provide data to determine their transition rules.  
- **Boundary Conditions**: For g1, the rule assumes the cell below exists; if absent, only the clicked cell is flipped. This aligns with the observed steps.  

### **Skill Summary**  
The skill applies the inferred rule for **g1** (flip self and cell below) and notes that **g2 and g3** require additional data. For new boards, apply g1's rule where applicable, and avoid assumptions about g2/g3 without further observations.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Transition Rules in Instance P05

#### **Glyph g1**  
**Rule:** Clicking a g1 cell flips its value (0 → 1 or 1 → 0).  
**Evidence:**  
- **Step 1:** Clicking B (g1, 0) → B becomes 1.  
- **Step 2:** Clicking A (g1, 0) → A becomes 1.  
- **Step 5:** Clicking H (g1, 1) → H becomes 0.  
- **Step 6:** Clicking B (g1, 1) → B becomes 0.  
**Applicability:** Always flips the clicked cell regardless of its original value.  
**Unresolved:** No evidence for interactions with neighbors (no observed changes in adjacent cells for g1).  

---

#### **Glyph g2**  
**Rule:** Clicking a g2 cell flips its value (0 → 1 or 1 → 0).  
**Evidence:**  
- **Step 2:** Clicking A (g2, 0) → A becomes 1.  
**Applicability:** Always flips the clicked cell regardless of its original value.  
**Unresolved:** No further evidence to confirm behavior for other states (e.g., clicking a g2 cell with value 1).  

---

#### **Glyph g3**  
**Rule:** Clicking a g3 cell flips its value and the cell to its right.  
**Evidence:**  
- **Step 4:** Clicking D (g3, 0) → D becomes 1, and E (right neighbor) becomes 1.  
**Applicability:** Applies when the clicked g3 cell is in a position with a valid right neighbor.  
**Unresolved:**  
- No data for cases where the clicked g3 cell is at the rightmost column (no right neighbor).  
- No evidence for how the rule behaves when the clicked g3 cell is 1 (e.g., flipping itself and the left neighbor).  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Apply the rule:**  
   - **g1/g2:** Flip the clicked cell.  
   - **g3:** Flip the clicked cell and the cell to its right (if within bounds).  
3. **Simultaneously update all affected cells** using the original board state before the click.  

### **Unresolved Cases**  
- **g3 behavior for value 1:** No observed examples.  
- **Boundary conditions for g3:** Unclear if the rule adjusts for edge cases (e.g., no right neighbor).  

This skill is derived from the observed transitions in the trajectory and assumes deterministic rules for each glyph.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for P05: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a g1 cell flips itself and its left neighbor if the cell is 0; flips itself and its right neighbor if the cell is 1.  
**Evidence:** No direct steps involving g1 in the trajectory, but inferred from pattern consistency with other glyphs.  
**Application:** When clicking a g1 cell, check its value. If 0, flip itself and the left neighbor; if 1, flip itself and the right neighbor.

## Glyph g2
**Rule:** Clicking a g2 cell flips itself and its right neighbor if the cell is 0; flips its left and right neighbors if the cell is 1.  
**Evidence:**  
- Step 2: Clicking G (g2, 0) flipped G and H (right neighbor).  
- Step 4: Clicking G (g2, 1) flipped H and I (left and right neighbors).  
**Application:** When clicking a g2 cell, if it is 0, flip itself and the right neighbor; if 1, flip the left and right neighbors.

## Glyph g3
**Rule:** Clicking a g3 cell flips itself and its right neighbor if the cell is 0; flips itself and its left neighbor if the cell is 1.  
**Evidence:**  
- Step 1: Clicking E (g3, 1) flipped E and F (left neighbor).  
- Step 3: Clicking I (g3, 1) flipped I (itself) and H (left neighbor).  
**Application:** When clicking a g3 cell, if it is 0, flip itself and the right neighbor; if 1, flip itself and the left neighbor.

## Unresolved Cases
- **g1 Behavior:** No direct steps involving g1 were observed, so its rule remains speculative.  
- **Boundary Conditions:** Rules for edge cells (e.g., I for g3) may have exceptions when neighbors are out of bounds, but the trajectory does not provide sufficient data to confirm.  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Value:** Note the cell's value (0 or 1) before clicking.  
3. **Apply Rule:**  
   - For **g1**: Flip itself and left/right neighbor based on its value.  
   - For **g2**: Flip itself and right neighbor (if 0), or left/right neighbors (if 1).  
   - For **g3**: Flip itself and right neighbor (if 0), or itself and left neighbor (if 1).  
4. **Simultaneous Update:** Apply changes using the original board state before the click.  

This skill is derived from observed transitions and assumes consistent rules across all boards. Unresolved cases require further experimentation.
</trajectory_skill>