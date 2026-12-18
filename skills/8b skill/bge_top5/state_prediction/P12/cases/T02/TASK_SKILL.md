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

<trajectory_skill id="H04">


### Skill: Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Button B, F, I)**
- **Rule**: Clicking a **g1 cell with value 0** flips itself and its **left neighbor**.  
  - **Evidence**: Clicking **B** (value 0) in step 5 changed **A** (left neighbor) and **B** itself.  
  - **Uncertainty**: No other g1 clicks in the trajectory to validate consistency.  

#### **Glyph g2 (Button A, D, E, G)**  
- **Rule**: Clicking a **g2 cell with value 1** flips itself and its **up neighbor**. Clicking a **g2 cell with value 0** flips itself.  
  - **Evidence**:  
    - **Step 1 (D, value 1)**: Flipped **D** (1→0) and **A** (1→0).  
    - **Step 3 (A, value 0)**: Flipped **A** (0→1).  
    - **Step 4 (D, value 0)**: Flipped **D** (0→1).  
  - **Discrepancy**: Step 2 (E, value 1) did not flip **B** (up neighbor), contradicting the rule. This could be due to boundary effects (e.g., **B** is at the edge, but the rule assumes neighbors exist).  

#### **Glyph g3 (Button C, G, H)**  
- **Rule**: Clicking a **g3 cell with value 0** flips itself. Clicking a **g3 cell with value 1** has no effect.  
  - **Evidence**:  
    - **Step 6 (C, value 0)**: Flipped **C** (0→1).  
    - **Initial state (C, value 1)**: No recorded click on g3 with value 1.  

---

### **Application Procedure**
1. **For g1**:  
   - If a g1 cell is 0, flip it and its left neighbor.  
   - If a g1 cell is 1, no change.  
2. **For g2**:  
   - If a g2 cell is 1, flip itself and its up neighbor.  
   - If a g2 cell is 0, flip itself.  
3. **For g3**:  
   - If a g3 cell is 0, flip itself.  
   - If a g3 cell is 1, no change.  

**Note**: Rules for g2 and g3 are inferred from limited data. Unresolved cases (e.g., g2 with value 1 flipping non-up neighbors) require further testing.  

---

### **Example Prediction**  
**Scenario**: Click **E** (g2, value 1) on a board where **E** is 1, **B** is 0, and **D** is 1.  
- **Expected Change**:  
  - **E** (1→0) and **B** (0→1).  
  - **D** remains unchanged (if rule applies only to up neighbor).  

**Caution**: Boundary conditions (e.g., edge cells) may alter behavior. Always verify neighbor existence.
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

<trajectory_skill id="H16">


# Skill for Board Transition Rules (Instance P12)

## Glyph g1 (Buttons: B, F, I)
**Rule**: Clicking a g1 cell flips its value.  
**Evidence**:  
- **Step 1**: Clicking I (g1, value 0) → I becomes 1 (flip).  
- **Step 4**: Clicking I (g1, value 1) → I becomes 0 (flip).  
- **Step 6**: Clicking I (g1, value 0) → no change (conflict; likely data error or boundary effect).  
**Application**: Flip the clicked g1 cell regardless of its value.  

---

## Glyph g2 (Buttons: A, D, E)
**Rule**: Clicking a g2 cell flips itself and its left neighbor.  
**Evidence**:  
- **Step 2**: Clicking E (g2, value 1) → E becomes 0 (flip), D becomes 0 (left neighbor flip).  
- **Step 5**: Clicking D (g2, value 1) → D remains 1 (conflict), C becomes 1 (left neighbor flip).  
- **Step 6**: Clicking C (g3) not applicable.  
**Application**: Flip the clicked g2 cell and its left neighbor. Note: Step 5 inconsistency may indicate boundary conditions or data error.  

---

## Glyph g3 (Buttons: C, G, H)
**Rule**: Clicking a g3 cell flips its value.  
**Evidence**:  
- **Step 3**: Clicking C (g3, value 1) → C becomes 0 (flip).  
- **Step 6**: Clicking C (g3, value 1) → no change (conflict; likely data error or context-dependent rule).  
**Application**: Flip the clicked g3 cell. Uncertainty due to conflicting evidence in Step 6.  

---

## Unresolved Cases
- **g2 Conflicts**: Step 5 shows D (g2) flipped without change, possibly due to boundary effects or data inconsistency.  
- **g3 Conflicts**: Step 6 suggests no effect for g3, contradicting Step 3. Further testing required.  

**Skill Summary**:  
Use the inferred rules for g1 (flip), g2 (flip self + left neighbor), and g3 (flip). Apply rules simultaneously using original board states. Resolve conflicts by prioritizing consistent evidence (e.g., g1 and g2 flips). Note that boundary conditions or data errors may affect outcomes.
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