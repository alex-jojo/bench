<trajectory_skill id="H01">


### Skill for P04: State-Transition Rules for Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule**: Clicking a g1 cell flips its value.  
**Supporting Evidence**:  
- In trajectory H01, clicking **D** (g1) changed its value from `1` to `0` (step 4). This directly confirms that g1 cells flip on click.  
**Unresolved Cases**:  
- No examples exist where a g1 cell is `0` and clicked. The rule assumes flipping occurs regardless of the initial state, but this is inferred from the single observed case.  

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell flips its value.  
**Supporting Evidence**:  
- In trajectory H01, clicking **H** (g2) changed its value from `1` to `0` (step 1). This confirms that g2 cells flip on click.  
**Unresolved Cases**:  
- No examples exist where a g2 cell is `0` and clicked. The rule assumes flipping occurs regardless of the initial state, but this is inferred from the single observed case.  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell flips its value. If the clicked cell was `1`, it also flips the **left neighbor**'s value (if it exists).  
**Supporting Evidence**:  
- **Step 2**: Clicking **E** (g3, value `1`) flipped itself to `0` and the left neighbor **D** (value `0`) to `1`.  
- **Step 3**: Clicking **C** (g3, value `1`) flipped itself to `0` and the left neighbor **B** (value `0`) to `1`.  
**Unresolved Cases**:  
- No examples exist where a g3 cell is `0` and clicked. The rule assumes flipping the left neighbor only when the clicked cell is `1`, but this is inferred from the observed cases.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Flip the clicked cell**'s value (regardless of its original state).  
3. **For g3**:  
   - If the clicked cell was `1`, **flip the left neighbor**'s value (if it exists).  
   - If the clicked cell was `0`, **no additional changes** are applied.  
4. **Apply all changes simultaneously** using the original board state.  

---

### **Key Uncertainties**  
- The behavior of g3 cells when clicked with value `0` is **untested**. The current rule assumes no additional changes, but this could be incorrect.  
- The rules for g1 and g2 are **confirmed** by direct observation, but their behavior for `0`-valued cells remains untested.  

This skill is derived from the observed trajectory and applies to the instance P04. It may require refinement if new data is available.
</trajectory_skill>

<trajectory_skill id="H08">


# Skill for Instance P04

## Glyph Transition Rules

### g1 (Buttons: D, G, I)
**Rule**: Clicking a g1 cell toggles the clicked cell itself.  
**Evidence**:  
- Clicking **G** (initial value 0) → toggles to 1.  
- Clicking **I** (initial value 1) → toggles to 0.  
- No neighbor changes observed in this trajectory.  

**Application**:  
- Clicking a g1 cell always flips its value.  
- Neighbor effects are not observed here, but rules may involve neighbors in other scenarios.  

---

### g2 (Buttons: B, F, H)
**Rule**: Clicking a g2 cell toggles the clicked cell itself.  
**Evidence**:  
- Clicking **B** (initial value 1) → toggles to 0.  
- No other g2 clicks in this trajectory.  

**Application**:  
- Similar to g1, clicking a g2 cell flips its value.  
- Neighbor interactions may exist but are not demonstrated here.  

---

### g3 (Buttons: A, C, E)
**Rule**: Clicking a g3 cell toggles the clicked cell itself.  
**Evidence**:  
- Clicking **E** (initial value 1) → toggles to 0.  
- Clicking **E** again (value 0) → toggles to 1.  

**Application**:  
- g3 behaves identically to g1 and g2 in this trajectory.  
- Neighbor effects are not observed, but rules may vary in other contexts.  

---

## Unresolved Cases
- **Neighbor Interactions**: The problem states that the effect depends on the clicked cell's value and neighbors, but this trajectory does not show any neighbor changes. Rules involving neighbors may apply in other scenarios.  
- **Boundary Conditions**: No clicks on edge or corner cells (e.g., D, G, I) with neighbor interactions are observed.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Toggle Value**: Flip the clicked cell's value (0 → 1 or 1 → 0).  
3. **Neighbor Rules**: If neighbors change, apply rules based on the clicked cell's original value and neighbor states (not demonstrated here).  

**Note**: This skill assumes that clicking toggles the cell itself. Neighbor rules require further observations to confirm.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Transition Rules in P04

## Glyph g1
**Rule**: Clicking a g1 cell flips its value.  
**Evidence**:  
- Clicking A (g1, original 1) changed A to 0.  
- Clicking I (g1, original 0) changed I to 1.  
**Application**: Flip the clicked cell regardless of its state.  

---

## Glyph g2
**Rule**: Clicking a g2 cell flips its value.  
**Evidence**:  
- Clicking H (g2, original 0) changed H to 1.  
**Application**: Flip the clicked cell regardless of its state.  

---

## Glyph g3
**Rule**:  
- If the clicked g3 cell is **0**, flip the cell and its **left neighbor**.  
- If the clicked g3 cell is **1**, flip the cell only.  
**Evidence**:  
- Clicking C (g3, original 0) flipped C (0→1) and B (1→0).  
- Clicking E (g3, original 1) flipped E (1→0).  
**Application**:  
- For a g3 cell with value 0: Flip the cell and its left neighbor.  
- For a g3 cell with value 1: Flip the cell only.  

---

## Unresolved Cases
- **Boundary Conditions**: If a g3 cell is on the leftmost column (no left neighbor), the rule for 0 would only flip the cell. This scenario is not tested in the provided trajectory.  
- **Neighbor Interactions**: The rules for g3 depend on the clicked cell's value, but interactions with other neighbors (e.g., right or below) are not explicitly observed.  

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check its current value** (0 or 1).  
3. **Apply the rule**:  
   - For g1 or g2: Flip the clicked cell.  
   - For g3:  
     - If value is 0: Flip the cell and its left neighbor.  
     - If value is 1: Flip the cell only.  
4. **Simultaneously update all affected cells** using the original board state.  

This skill is derived from the provided trajectory and applies to all boards in the instance.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for P04 Instance

#### **Glyph g1 Transition Rule**
- **Rule**: Clicking a g1 cell toggles its value.
- **Evidence**: 
  - Clicking G (g1) toggled it from 1 to 0 (step 3).
  - Clicking D (g1) toggled it from 0 to 1 (step 5).
- **Application**: Regardless of the cell's current value, a click on a g1 cell flips its state.

#### **Glyph g2 Transition Rule**
- **Rule**: Clicking a g2 cell toggles its value.
- **Evidence**: 
  - Clicking H (g2) toggled it from 0 to 1 (step 2).
- **Application**: A click on a g2 cell always flips its state, irrespective of its neighbors or value.

#### **Glyph g3 Transition Rule**
- **Rule**: 
  - If the clicked g3 cell is **0**, toggle itself and its **left neighbor**.
  - If the clicked g3 cell is **1**, toggle itself.
- **Evidence**: 
  - Clicking E (g3, 0) toggled itself (0→1) and its left neighbor D (1→0) (step 1).
  - Clicking A (g3, 1) toggled itself (1→0) (step 4).
- **Application**: 
  - For g3 cells, check the cell's value before the click. If 0, toggle the cell and its left neighbor (if exists). If 1, toggle the cell alone. Neighbors are updated based on the original board state.

---

### **Unresolved Cases**
- **Boundary Conditions**: The rule for g3 assumes the left neighbor exists. If a g3 cell is at the leftmost column (e.g., A), toggling its left neighbor is skipped. This is consistent with the observed behavior (e.g., clicking A toggled itself only when it was 1).
- **Other Neighbors**: The rule does not specify effects on other neighbors (e.g., up, down, right). This is not tested in the given trajectory, so alternative explanations remain possible.

---

### **Application Procedure**
1. **Identify the Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Value**: For g3, note the cell's value before the click.
3. **Apply Rule**:
   - **g1/g2**: Toggle the cell's value.
   - **g3**:
     - If value is **0**: Toggle the cell and its left neighbor (if exists).
     - If value is **1**: Toggle the cell alone.
4. **Simultaneous Updates**: All changes are applied using the original board state before the click.

This skill is derived from the observed transitions in the provided trajectory and applies to any board configuration within the instance.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: When clicked and its value is **1**, it **flips itself**.  
**Evidence**: Clicking button **I** (g1) when it was **1** in the fourth step caused it to change from **1** to **0**.  
**Uncertainty**: No evidence for behavior when g1 is **0**.

## Glyph g2
**Rule**: When clicked and its value is **1**, it **flips itself and its right neighbor**.  
**Evidence**: Clicking button **B** (g2) when it was **1** in the third step caused **B** and **C** to flip from **1→0** and **1→0**.  
**Uncertainty**: No evidence for behavior when g2 is **0**.

## Glyph g3
**Rule**: When clicked and its value is **0**, it **flips itself and its left neighbor**.  
**Evidence**:  
- Clicking **C** (g3, 0) in the first step flipped **B** (0→1) and **C** (0→1).  
- Clicking **E** (g3, 0) in the second step flipped **D** (0→1) and **E** (0→1).  
**Uncertainty**: No evidence for behavior when g3 is **1**.

---

### Application Procedure
1. **Check the clicked cell's original value** (before the click).  
2. **Apply the glyph-specific rule** based on the value:  
   - For **g1**: If value is **1**, flip itself.  
   - For **g2**: If value is **1**, flip self and right neighbor.  
   - For **g3**: If value is **0**, flip self and left neighbor.  
3. **Clamp changes to board boundaries** (no wrap-around).  
4. **Apply all changes simultaneously** using the original board state.  

### Unresolved Cases
- **g1 when 0**: No observed behavior.  
- **g2 when 0**: No observed behavior.  
- **g3 when 1**: No observed behavior.  

This skill is based on the provided trajectory (H19) and applies to the rules inferred from the observed transitions. Untested cases require further experimentation.
</trajectory_skill>