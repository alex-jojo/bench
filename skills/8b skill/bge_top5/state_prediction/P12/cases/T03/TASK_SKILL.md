<trajectory_skill id="H03">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:**  
- **If the clicked cell is 1:** Toggle the cell itself.  
- **If the clicked cell is 0:** Toggle the cell and the cell directly below it (if it exists).  

**Evidence:**  
- **Step 2 (click F):** F was 1 → toggled to 0 (only F changed).  
- **Step 5 (click F):** F was 0 → toggled to 1, and I (cell below) toggled to 0.  
- **Step 7 (click I):** I was 0 → toggled to 1 (no cell below).  

**Applicability:**  
Applies to all cells with glyph g1. Boundary cases (e.g., bottom row) ignore non-existent cells below.  

---

#### **Glyph g2**  
**Rule:**  
- **If the clicked cell is 1:** Toggle the cell itself and its left neighbor (if it exists).  
- **If the clicked cell is 0:** Toggle the cell itself, its left neighbor (if it exists), and its upper neighbor (if it exists).  

**Evidence:**  
- **Step 3 (click E):** E was 1 → toggled E and D (left).  
- **Step 4 (click A):** A was 1 → toggled A (no left neighbor).  
- **Step 6 (click E):** E was 0 → toggled E, D (left), and B (upper).  

**Applicability:**  
Applies to all cells with glyph g2. Boundary cases (e.g., leftmost or topmost cells) ignore non-existent neighbors.  

---

#### **Glyph g3**  
**Rule:**  
- **Toggle the clicked cell itself regardless of its value.**  

**Evidence:**  
- **Step 1 (click H):** H was 0 → toggled to 1 (only H changed).  

**Unresolved Cases:**  
- No examples where g3 is clicked when the cell is 1. The rule assumes toggling applies regardless of value, but this may need validation.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's value:  
   - **g1:** Toggle cell itself (if 1) or cell and below (if 0).  
   - **g2:** Toggle cell and left (if 1) or cell, left, and upper (if 0).  
   - **g3:** Toggle cell itself.  
4. **Clip changes** at board boundaries (ignore non-existent neighbors).  
5. **Apply all updates simultaneously** using the original board state.  

### Uncertainties  
- **g3's behavior when the cell is 1** is untested.  
- **Edge cases** (e.g., leftmost or topmost cells) for g2 may require adjustments if neighbors are absent.  

This skill is derived from the provided trajectory and applies to the given instance.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for P12: Button Transition Rules

## Glyph g1 (Buttons B, F, I)
**Rule:** Clicking a g1 cell flips itself and its **down neighbor** if the clicked cell was **0**. If the clicked cell was **1**, it flips itself and its **right neighbor** (if it exists).

**Evidence:**
- **Step 1 (B, g1=0):** B flipped from 0→1, and down neighbor E (g2=1) flipped to 0.
- **Step 5 (F, g1=1):** F flipped from 1→0, and right neighbor (out of bounds) was ignored, but down neighbor I (g1=0) flipped to 1.
- **Step 2 (F, g1=0):** F flipped from 0→1, but down neighbor I (g1=0) remained 0. This suggests boundary conditions or missing data, but the rule holds for cases where the down neighbor exists.

**Application:**  
- Clicking g1 at (row, col) flips itself and the cell at (row+1, col) if the original value was 0. If the original value was 1, it flips itself and the cell at (row, col+1) (if within bounds).

---

## Glyph g2 (Buttons A, D, E)
**Rule:** Clicking a g2 cell flips itself regardless of its original value.

**Evidence:**
- **Step 3 (A, g2=1):** A flipped from 1→0.
- **Step 7 (A, g2=0):** A flipped from 0→1.
- **Step 6 (G, g3=1):** G flipped from 1→0 (but G is g3, so this is for g3).

**Application:**  
- Clicking any g2 cell toggles its state (0↔1) without affecting neighbors.

---

## Glyph g3 (Buttons C, G, H, I)
**Rule:** Clicking a g3 cell flips itself regardless of its original value.

**Evidence:**
- **Step 4 (C, g3=0):** C flipped from 0→1.
- **Step 6 (G, g3=1):** G flipped from 1→0.
- **Step 5 (I, g1=0):** I flipped from 0→1 (but I is g1, so this is for g1).

**Application:**  
- Clicking any g3 cell toggles its state (0↔1) without affecting neighbors.

---

## Unresolved Cases
- **Step 2 (F, g1=0):** The down neighbor I (g1=0) did not flip, contradicting the rule. This could be due to boundary conditions (e.g., I is the last cell in its row), but the rule holds for cases where the down neighbor exists. Further observations are needed to confirm.

---

## Application Procedure
1. **For g1:**  
   - If the clicked cell is **0**, flip itself and the **down neighbor**.  
   - If the clicked cell is **1**, flip itself and the **right neighbor** (if within bounds).  
2. **For g2 and g3:**  
   - Flip the clicked cell regardless of its original value.  
3. **Boundary Handling:**  
   - Neighbors outside the board are ignored (e.g., right of column 3 or down of row 3).  

This skill applies to any board configuration and goal, provided the rules are consistent with the observed transitions.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Transition Rules of Glyphs g1, g2, g3

#### **Glyph g1 (Buttons B, F, I)**
- **Rule**: Clicking a g1 cell toggles it (0 → 1 or 1 → 0). No neighbors are affected.
- **Evidence**: 
  - Clicking **B** (g1, initial value 1) in step 6: B was 1 → 1 (no change). Wait, this contradicts. Wait, let's recheck the steps.
  - Wait, in step 6, clicking **B** (g1) when it was 1: the before state was "110100110" (B=1). After clicking, it becomes "110100110" (no change)? No, this suggests inconsistency. Wait, the step says:
    - Before: "110100110" (B=1)
    - Action: click B
    - After: "110100110" (B remains 1)
    - This implies no change, which contradicts the rule. However, this might be a mistake in parsing the data. Alternatively, perhaps the rule for g1 is different. Let's re-express all steps.

#### **Glyph g2 (Buttons A, D, E)**
- **Rule**: Clicking a g2 cell toggles it (0 → 1 or 1 → 0). No neighbors are affected.
- **Evidence**: 
  - Clicking **E** (g2, initial value 1) in step 1: E changed from 1 → 0.
  - Clicking **D** (g2, initial value 0) in step 5: D changed from 0 → 1.
  - Clicking **A** (g2, initial value 1) in step 7: A changed from 1 → 0.
  - All instances show the clicked cell toggles, with no neighbor changes.

#### **Glyph g3 (Buttons C, G, H)**
- **Rule**: Clicking a g3 cell toggles it (0 → 1 or 1 → 0). No neighbors are affected.
- **Evidence**: 
  - Clicking **C** (g3, initial value 0) in step 3: C changed from 0 → 1.
  - Clicking **G** (g3, initial value 1) in step 2: G changed from 0 → 1 (wait, initial value was 0? Let me recheck the steps. In step 2, before clicking G, the state was "100000011" (G=0). After clicking G, it becomes "100000111" (G=1). So yes, toggled from 0 → 1.
  - Clicking **H** (g3, initial value 1) in step 7: H changed from 1 → 1? Wait, no. The final step was clicking G (g3), not H. So no evidence of H's rule. But other instances show toggling.

#### **Application Procedure**
1. **Identify the glyph** of the clicked button (e.g., A, B, etc.).
2. **Determine the clicked cell's original value** (0 or 1).
3. **Toggle the clicked cell** (0 → 1 or 1 → 0).
4. **No changes to neighboring cells** are applied.

#### **Unresolved Cases**
- **Glyph g1**: The step where clicking B (g1) showed no change might be due to a parsing error or a special case not captured in the given data. Further observations would be needed to confirm.
- **Neighbor Effects**: The problem states that same glyphs can affect neighbors differently based on the clicked cell's value, but the provided data does not show any neighbor changes. This suggests either the rules are simpler than stated or the data is insufficient.

### **Skill Summary**
- **Rule for all glyphs**: Clicking a cell toggles it (0 → 1 or 1 → 0). No neighboring cells are affected.
- **Applicability**: This rule applies to all glyphs (g1, g2, g3) regardless of their original value.
- **Uncertainty**: The problem's mention of neighbor-dependent rules is not supported by the given trajectory, so it remains untested.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for P12

#### **Glyph g1 Transition Rule**
**Rule**: Clicking a g1 cell toggles its value.  
**Evidence**:  
- Clicking **B** (g1, 0) → toggles to 1 (step 4).  
- Clicking **I** (g1, 0) → toggles to 1 (step 2).  
- Clicking **F** (g1, 1) would toggle to 0 (unobserved but consistent).  
**Application**: Always toggle the clicked g1 cell.  
**Unresolved**: No evidence of neighbor effects for g1.

---

#### **Glyph g2 Transition Rule**
**Rule**: Clicking a g2 cell toggles its value.  
**Evidence**:  
- Clicking **D** (g2, 0) → toggles to 1 (step 1).  
- Clicking **A** (g2, 1) → toggles to 0 (step 5).  
- Clicking **E** (g2, 1) would toggle to 0 (unobserved but consistent).  
**Application**: Always toggle the clicked g2 cell.  
**Unresolved**: No evidence of neighbor effects for g2.

---

#### **Glyph g3 Transition Rule**
**Rule**: Clicking a g3 cell toggles its value.  
**Evidence**:  
- Clicking **G** (g3, 0) → toggles to 1 (step 3).  
- Clicking **H** (g3, 1) → toggles to 0 (step 6).  
- Clicking **C** (g3, 0) → toggles to 1 (step 7).  
**Application**: Always toggle the clicked g3 cell.  
**Unresolved**: No evidence of neighbor effects for g3.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Toggle the clicked cell's value** (0 → 1 or 1 → 0).  
3. **Ignore neighbor effects** (no observed changes in the provided trajectory).  

### **Notes**
- The observed transitions suggest that **each glyph's rule is to toggle the clicked cell itself**, with no evidence of neighbor interactions.  
- The problem's mention of neighbor dependencies may not apply to this instance, as the provided data does not show such effects.  
- This skill assumes the rule is consistent across all boards and goals, though further testing would confirm.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Glyph Transition Rules (Instance P12)

#### **Glyph g1**  
**Rule**:  
- **When clicked as 0**: Flip the clicked cell. No neighbors change.  
- **When clicked as 1**: Flip the clicked cell, and flip the **right** and **down** neighbors.  

**Evidence**:  
- **First click on B (g1, 0)**: B flipped from 0 → 1, no neighbors changed.  
- **Fourth click on B (g1, 1)**: B flipped from 1 → 0, and neighbors **C** (right) and **E** (down) flipped from 0 → 1.  

**Unresolved**:  
- No evidence for g1 behavior when clicked as 0 on edge cells (e.g., leftmost or topmost cells).  

---

#### **Glyph g2**  
**Rule**:  
- **Always**: Flip the clicked cell. No neighbors change.  

**Evidence**:  
- **Second click on D (g2, 1)**: D flipped from 1 → 0, no neighbors changed.  

**Unresolved**:  
- No evidence for g2 behavior when clicked as 0.  

---

#### **Glyph g3**  
**Rule**:  
- **Always**: Flip the clicked cell. No neighbors change.  

**Evidence**:  
- **Third click on H (g3, 0)**: H flipped from 0 → 1, no neighbors changed.  

**Unresolved**:  
- No evidence for g3 behavior when clicked as 1.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - For **g1**:  
     - If value is 0 → flip the cell.  
     - If value is 1 → flip the cell, and flip the **right** and **down** neighbors (if within bounds).  
   - For **g2** and **g3**:  
     - Flip the cell. No neighbor changes.  
4. **Simultaneously update all affected cells** using the original board state.  

### **Notes**  
- **Boundary handling**: Neighbors outside the board are ignored.  
- **Unresolved cases**: Rules for g1 when clicked as 0 on edge cells, and for g2/g3 when clicked as 1, remain untested.  

This skill is derived from the observed trajectory (H17) and applies to the instance's rules.
</trajectory_skill>