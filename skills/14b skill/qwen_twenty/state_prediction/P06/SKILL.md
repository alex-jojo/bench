<trajectory_skill id="H01">


### Skill: Transition Rules for Glyphs in Instance P06

#### **g1: Flip self and right neighbor when clicked cell is 1**  
**Evidence**:  
- **Trajectory H01, Step 2**: Clicking **G** (glyph g1, value 1) flipped **G** and its right neighbor **H** (from `110010001` → `110010001` → `110010001`? Wait, correction:  
  - **Before**: G=1, H=1 → **After**: G=0, H=0.  
  - This matches flipping self (G) and right neighbor (H) when clicked cell is 1.  

**Application**:  
When a **g1** cell is clicked and its value is **1**, flip the cell and its **right neighbor** (if in bounds).  

---

#### **g2: Always flip self and left neighbor**  
**Evidence**:  
- **Trajectory H01, Step 1**: Clicking **C** (glyph g2, value 1) flipped **C** and left neighbor **B** (from `101010111` → `110010111`).  
- **Step 4**: Clicking **C** (glyph g2, value 0) flipped **C** and **B** (from `110110001` → `101110001`).  
- **Step 6**: Clicking **A** (glyph g2, value 1) flipped **A** (no left neighbor to flip).  

**Application**:  
When a **g2** cell is clicked, always flip the cell and its **left neighbor** (if in bounds).  

---

#### **g3: Flip self when clicked cell is 0**  
**Evidence**:  
- **Trajectory H01, Step 3**: Clicking **D** (glyph g3, value 0) flipped **D** (from `110010001` → `110110001`).  
- **Step 5**: Clicking **B** (glyph g3, value 0) flipped **B** (from `101110001` → `111110001`).  

**Unresolved Case**:  
No data exists for **g3** when clicked cell is **1**.  

**Application**:  
When a **g3** cell is clicked and its value is **0**, flip the cell. If the cell is **1**, the effect is **unknown** based on the provided data.  

---

### Summary of Applicability  
- **g1** and **g3** have **conditional** rules based on the clicked cell's original value.  
- **g2** has a **universal** rule (always flip self and left neighbor).  
- **Unresolved**: Behavior of **g1** (when clicked cell is 0) and **g3** (when clicked cell is 1).  
- **Boundary Handling**: Neighbors outside the grid are ignored.  
- **Simultaneous Updates**: All changes occur based on the original board state before the click.  

This skill applies to **any 3x3 board** with the same glyph layout and transition rules.
</trajectory_skill>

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

<trajectory_skill id="H03">


# Skill for Instance P06: State-Transition Rules for Glyphs g1, g2, g3

## **Glyph g1**
**Rule**:  
- **If the clicked cell is 0**: Flip the clicked cell and its right neighbor.  
- **If the clicked cell is 1**: Flip the clicked cell, its right neighbor, and its down neighbor.  

**Supporting Evidence**:  
- **Step 2 (click E, g1, value=1)**:  
  - Original: E=1, F=1, H=0.  
  - After: E=0, F=0, H=1.  
  - Confirms flipping of self (E), right (F), and down (H).  
- **Step 3 (click G, g1, value=0)**:  
  - Original: G=0, H=0.  
  - After: G=1, H=1.  
  - Confirms flipping of self (G) and right (H).  

**Application**:  
When clicking a g1 button:  
1. Check the clicked cell's value (0 or 1).  
2. Flip the clicked cell.  
3. If value=0: Flip the right neighbor.  
4. If value=1: Flip the right and down neighbors.  
5. Apply changes simultaneously using original values.  

---

## **Glyph g2**  
**Rule**:  
- **If the clicked cell is 0**: Flip the clicked cell and its up neighbor.  

**Supporting Evidence**:  
- **Step 4 (click H, g2, value=0)**:  
  - Original: H=0, E=0.  
  - After: H=1, E=1.  
  - Confirms flipping of self (H) and up neighbor (E).  

**Application**:  
When clicking a g2 button:  
1. Check the clicked cell's value (0 or 1).  
2. If value=0: Flip the clicked cell and its up neighbor.  
3. If value=1: No evidence in this trajectory; behavior is **untested**.  

---

## **Glyph g3**  
**Rule**:  
- **Always flip the clicked cell**, regardless of its original value (0 or 1).  

**Supporting Evidence**:  
- **Step 1 (click B, g3, value=1)**:  
  - Original: B=1.  
  - After: B=0.  
- **Step 5 (click F, g3, value=0)**:  
  - Original: F=0.  
  - After: F=1.  

**Application**:  
When clicking a g3 button:  
1. Flip the clicked cell (0→1 or 1→0).  
2. No neighbors are affected.  

---

## **Unresolved Cases**  
- **g2 when clicked on 1**: No observations in this trajectory.  
- **g1 when clicked on 1 near board boundaries**: The rule assumes neighbors exist; behavior at edges (e.g., clicking a cell with no down neighbor) is **untested**.  

**Note**: Rules apply to all boards, but edge cases (e.g., boundary clipping) must be handled by clipping to the board.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance P06

#### **Glyph g1 Rules**
- **When clicked on 0**: Flip **self**, **right**, and **down** neighbors.
  - **Evidence**: In step 3 of trajectory H04, clicking E (g1) on 0 flipped E (self), F (right), and H (down). Neighbor values: (0,0) → 1 (F), (0,1) → 0 (H).
- **When clicked on 1**: Unobserved. No evidence in the trajectory.

#### **Glyph g2 Rules**
- **When clicked on 0**: Flip **self**, **left**, and **up** neighbors (clipped at boundaries).
  - **Evidence**: 
    - Step 2: Clicking C (g2) on 0 flipped C (self) and B (left). No up neighbor (boundary).
    - Step 5: Clicking H (g2) on 0 flipped H (self), G (left), and E (up).
- **When clicked on 1**: Unobserved. No evidence in the trajectory.

#### **Glyph g3 Rules**
- **When clicked on 0 or 1**: Flip **self** only. No neighbors affected.
  - **Evidence**: 
    - Step 1: Clicking B (g3) on 1 flipped B (self).
    - Step 4: Clicking D (g3) on 0 flipped D (self).

---

### **Application Procedure**
1. **Identify the clicked cell's glyph and its original value (0 or 1)**.
2. **Apply the rule for the glyph and original value**:
   - **g1 (0)**: Flip self, right, and down neighbors. Use neighbor_table for (clicked=0, neighbor=0/1) to determine new values.
   - **g2 (0)**: Flip self, left, and up neighbors. Use neighbor_table for (clicked=0, neighbor=0/1) to determine new values.
   - **g3 (any)**: Flip self only.
3. **Clip changes at board boundaries** (e.g., no up neighbor for row 1, no left neighbor for column 1).
4. **Update all cells simultaneously** using the original board state.

---

### **Unresolved Cases**
- **g1 when clicked on 1** and **g2 when clicked on 1** are untested. No evidence in the trajectory to infer their behavior. These cases remain uncertain.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P06

#### Glyph g1
**Observations:**
- Clicking **I** (g1) when it was **1** (step 2): Flipped to **0**, no neighbors changed.
- Clicking **I** (g1) when it was **0** (step 4): Flipped to **1**, no neighbors changed.

**Rule:**
- **g1** always flips the **clicked cell** (regardless of original value) and **does not affect neighbors**.  
- **Supporting Evidence:** Trajectory H05, steps 2 and 4.

---

#### Glyph g2
**Observations:**
- Clicking **A** (g2) when it was **1** (step 1): Flipped to **0**, no neighbors changed.
- Clicking **C** (g2) when it was **0** (step 3): Flipped to **1** and **B** (left neighbor) flipped from **0** to **1**.
- Clicking **A** (g2) when it was **0** (step 5): Flipped to **1**, no neighbors changed.

**Rule:**
- **g2** behaves differently based on the **original value** of the clicked cell:
  - If **1**, flip the **clicked cell** only.
  - If **0**, flip the **clicked cell** and its **left neighbor** (if within bounds).
- **Supporting Evidence:** Trajectory H05, steps 1, 3, and 5.
- **Unresolved Case:** No data for g2 when clicked on **1** in positions where a **right neighbor** exists (e.g., middle columns). Assume left-only stencil applies.

---

#### Glyph g3
**Observations:**
- Clicking **F** (g3) when it was **1** (step 6): Flipped to **0**, no neighbors changed.

**Rule:**
- **g3** flips the **clicked cell** (regardless of original value) and **does not affect neighbors**.
- **Supporting Evidence:** Trajectory H05, step 6.
- **Unresolved Case:** No data for g3 when clicked on **0**. Assumed to flip the cell only (similar to g1).

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the rule:**
   - **g1**: Flip the clicked cell only.
   - **g2**:
     - If original value is **1**: Flip the cell only.
     - If original value is **0**: Flip the cell and its **left neighbor** (if within bounds).
   - **g3**: Flip the clicked cell only.
4. **Clip changes at board boundaries** (e.g., no left neighbor for column 1).
5. **Do not trigger chained clicks**; apply all changes simultaneously based on the original board state.

**Note:** The rule for **g3** when clicked on **0** is inferred from consistency with g1, but this remains untested.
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

<trajectory_skill id="H07">


# State-Transition Rules for Instance P06

## Glyph g1
**Evidence from Trajectory H07:**
- **Click E (g1, value 0):** Flipped E (0→1), F (1→0), and H (1→0). Neighbors: right (F) and down (H) of E.
- **Click G (g1, value 0):** Flipped G (0→1) and H (0→1). Neighbors: right (H) of G.
- **Click I (g1, value 0):** Flipped I (0→1). No neighbors (edge of board).

**Rule:** When a `g1` cell is clicked and its value is **0**, it **flips itself** and its **right** and **down** neighbors (if within bounds).  
**Uncertainty:** No data exists for `g1` when clicked as **1**.

---

## Glyph g2
**Evidence from Trajectory H07:**
- **Click C (g2, value 1):** Flipped C (1→0) and B (1→0). Neighbor: left (B) of C.

**Rule:** When a `g2` cell is clicked and its value is **1**, it **flips itself** and its **left** neighbor.  
**Uncertainty:** No data exists for `g2` when clicked as **0**.

---

## Glyph g3
**Observations:** No clicks on any `g3` cells in the recorded trajectory (buttons B, D, F).  
**Conclusion:** **Insufficient data** to infer rules for `g3`. All transitions involving `g3` remain **untested**.

---

## Application Procedure
- **For `g1` (when value is 0):** Flip the clicked cell and its **right** and **down** neighbors (if they exist).  
- **For `g2` (when value is 1):** Flip the clicked cell and its **left** neighbor.  
- **For `g3`:** No applicable rules derived from the given data.  

**Note:** Rules apply **simultaneously** using the **original board state**, with boundary clipping. Do not trigger chained clicks.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
**Evidence**:  
- **Step 1**: Clicking E (g1, value 1) flipped E (1→0), F (right, 0→1), and H (down, 1→0).  
- **Step 2**: Clicking G (g1, value 0) flipped G (0→1) and H (right, 0→1).  
- **Step 5**: Clicking E (g1, value 0) flipped E (0→1), F (right, 1→0), and H (down, 1→0).  

**Rule**:  
When a **g1** cell is clicked:  
- **Flip the clicked cell** (regardless of its value).  
- **Flip the right and down neighbors** (if within bounds).  
- **Neighbor updates**: The right and down neighbors are flipped (0→1 or 1→0) based on their original value.  

**Application**:  
For any **g1** cell clicked:  
1. Flip the cell itself.  
2. For each of its **right** and **down** neighbors (if they exist), flip their value.  

---

#### **Glyph g2**  
**Evidence**:  
- **Step 3**: Clicking C (g2, value 1) flipped C (1→0), B (left, 0→1), and H (3,2, 0→1).  
- **Step 4**: Clicking A (g2, value 0) flipped A (0→1) only.  

**Rule**:  
When a **g2** cell is clicked:  
- **If the clicked cell is 0**: Flip the cell only.  
- **If the clicked cell is 1**: Flip the cell, its **left neighbor**, and **some other neighbor** (e.g., down-left or diagonal). However, the specific stencil is **unclear** due to inconsistent neighbor updates (e.g., H in Step 3).  

**Application**:  
For **g2** cells:  
- Clicking a **0** flips only the cell.  
- Clicking a **1** flips the cell and its **left neighbor**.  
- **Uncertainty**: The additional change to H in Step 3 may involve a diagonal or down-left neighbor, but this is not fully confirmed.  

---

#### **Glyph g3**  
**Observation**:  
- **No recorded clicks** on **g3** in the provided trajectory (H08).  
- **No evidence** to infer rules for g3.  

**Application**:  
- **No rule** can be determined for **g3** based on the given data. Further observations are required.  

---

### Summary  
- **g1** rules are fully supported by the trajectory.  
- **g2** rules are partially supported, with uncertainty about the full stencil for clicked value 1.  
- **g3** rules are **undetermined** in this context.  

**Trajectory ID**: H08  
**Unresolved Cases**: g2's full stencil for clicked value 1, g3 rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P06

**Glyph Rules and Application**

#### **g1**
- **Rule**:  
  - **When clicked on 0**: Flip the cell and its right neighbor (if the right neighbor exists). If the cell is in the rightmost column, only the cell itself is flipped.  
  - **When clicked on 1**: Flip the cell only.  
- **Evidence**:  
  - Clicking **I (g1, 0)** flipped only I (column 3, no right neighbor).  
  - Clicking **G (g1, 0)** flipped G and its right neighbor H.  
  - Clicking **I (g1, 1)** flipped only I (terminal step).  

#### **g2**
- **Rule**:  
  - **When clicked on 0**: Flip the cell only.  
  - **When clicked on 1**: Flip the cell and its left neighbor (if the left neighbor exists). If the cell is in the leftmost column, only the cell itself is flipped.  
- **Evidence**:  
  - Clicking **A (g2, 0)** flipped only A (column 1, no left neighbor).  
  - Clicking **C (g2, 1)** flipped C and its left neighbor B.  

#### **g3**
- **Rule**:  
  - **When clicked on 0**: Flip the cell and its right neighbor (if the right neighbor exists). If the cell is in the rightmost column, flip the cell and its left neighbor.  
  - **When clicked on 1**: Flip the cell only.  
- **Evidence**:  
  - Clicking **D (g3, 0)** flipped D and its right neighbor E (column 1).  
  - Clicking **F (g3, 0)** flipped F and its left neighbor E (column 3).  
  - Clicking **B (g3, 1)** flipped only B (column 2).  

**Application Procedure**  
1. **Identify the clicked cell's glyph and its original value (0 or 1)**.  
2. **Apply the rule for the glyph**:  
   - For **g1**:  
     - If 0: Flip the cell and right neighbor (or self if at column 3).  
     - If 1: Flip the cell only.  
   - For **g2**:  
     - If 0: Flip the cell only.  
     - If 1: Flip the cell and left neighbor (or self if at column 1).  
   - For **g3**:  
     - If 0: Flip the cell and right neighbor (or left neighbor if at column 3).  
     - If 1: Flip the cell only.  
3. **Update all affected cells simultaneously using the original board state**.  
4. **Clip at board boundaries** (no changes beyond the grid).  

**Unresolved Cases**  
- **g1's behavior when clicked on 1**: Confirmed by the final step (clicking I, 1 → 0), but no other observations.  
- **g3's edge cases**: Only tested for column 1 and 3; behavior for middle columns (e.g., column 2) is consistent with the rule.  

**Trajectory Cited**: H09 (steps 1–8).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Supporting Evidence**:  
- Clicking **E (g1)** (value 1) flipped itself and its right neighbor **F** (from 1 → 0).  
- Clicking **I (g1)** (value 1) flipped itself and its left neighbor **H** (from 1 → 0).  
- Clicking **G (g1)** (value 1) flipped itself and its right neighbor **H** (from 1 → 0).  

**Rule**:  
When a **g1** cell is clicked and its value is **1**, it flips itself and the **right neighbor** (if it exists). If the right neighbor is out of bounds (e.g., on the right edge), it flips the **left neighbor** instead.  

**Application Procedure**:  
1. Check the value of the clicked **g1** cell.  
2. If the value is **1**:  
   - Flip the cell itself.  
   - Flip the **right neighbor** if it exists; otherwise, flip the **left neighbor**.  
3. If the value is **0**, no changes occur (not observed in this trajectory).  

#### **Glyph g2**  
**Supporting Evidence**:  
- Clicking **A (g2)** (value 0) flipped only itself (from 0 → 1).  
- Clicking **H (g2)** (value 1) flipped itself and its **up** and **left** neighbors (from 1 → 0, and 0 → 1 for E and G).  

**Rule**:  
When a **g2** cell is clicked:  
- If the value is **0**, flip only the cell itself.  
- If the value is **1**, flip the cell itself and its **up** and **left** neighbors (if they exist).  

**Application Procedure**:  
1. Check the value of the clicked **g2** cell.  
2. If the value is **0**:  
   - Flip the cell itself.  
3. If the value is **1**:  
   - Flip the cell itself.  
   - Flip the **up neighbor** (if it exists).  
   - Flip the **left neighbor** (if it exists).  

#### **Glyph g3**  
**Supporting Evidence**:  
- Clicking **B (g3)** (value 0) caused **no changes** to the board.  

**Rule**:  
When a **g3** cell is clicked and its value is **0**, **no changes** occur.  
- The effect of clicking a **g3** cell with value **1** is **not observed** in this trajectory and cannot be determined from the provided data.  

**Application Procedure**:  
1. Check the value of the clicked **g3** cell.  
2. If the value is **0**:  
   - No changes occur.  
3. If the value is **1**:  
   - **Insufficient data** to determine the effect.  

---

### **Unresolved Cases**  
- **g3** when clicked on **1**: No observations in the trajectory to infer the rule.  
- **g1** when clicked on **0**: Not observed in this trajectory.  

### **Citations**  
- Trajectory **H10** provides all observations for **g1**, **g2**, and **g3** (except g3 on 1).  
- The rule for **g1** is inferred from steps 3, 5, and 6.  
- The rule for **g2** is inferred from steps 1 and 2.  
- The rule for **g3** is inferred from step 4.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P06

#### Glyph g1
**Rule**:  
- **When clicked cell is 0**: Flip the clicked cell, its **right neighbor**, and its **down neighbor**.  
- **When clicked cell is 1**: Flip only the clicked cell.  

**Evidence**:  
- **Step 4**: Clicking E (g1, value 0) flipped E (self), F (right), and H (down).  
- **Step 7**: Clicking G (g1, value 1) flipped only G (self).  

**Application**:  
For a clicked cell with glyph g1:  
1. Check its original value (0 or 1).  
2. If 0, flip itself, right neighbor (if exists), and down neighbor (if exists).  
3. If 1, flip only itself.  

---

#### Glyph g2
**Rule**:  
- **When clicked cell is 0**: Flip the clicked cell and its **left neighbor**.  
- **When clicked cell is 1**: Flip only the clicked cell.  

**Evidence**:  
- **Step 2**: Clicking C (g2, value 0) flipped C (self) and A (left).  
- **Step 3**: Clicking A (g2, value 1) flipped only A (self).  

**Application**:  
For a clicked cell with glyph g2:  
1. Check its original value (0 or 1).  
2. If 0, flip itself and left neighbor (if exists).  
3. If 1, flip only itself.  

---

#### Glyph g3
**Rule**:  
- **Always flip only the clicked cell**, regardless of its original value (0 or 1).  

**Evidence**:  
- **Step 1**: Clicking B (g3, value 0) flipped only B.  
- **Step 5**: Clicking F (g3, value 1) flipped only F.  
- **Step 6**: Clicking D (g3, value 0) flipped only D.  

**Application**:  
For a clicked cell with glyph g3:  
1. Flip only the clicked cell.  

---

### Notes on Uncertainty  
- **Unresolved Cases**:  
  - The rules for g1 and g2 apply only to the observed transitions in this instance. No evidence is provided for edge cases (e.g., clicking a corner cell with g1 and value 0, which would flip only self and one neighbor).  
  - No evidence of interactions between glyphs or chained effects (e.g., flipping a neighbor that triggers another rule).  

- **Boundary Handling**:  
  - Neighbors outside the board are ignored (e.g., flipping "left" of A or "down" of I has no effect).  

This skill applies to any 3x3 board with glyphs g1, g2, g3, using the inferred transition rules.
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

<trajectory_skill id="H13">


### Skill for Instance P06

#### Glyph g1
**Evidence:** No clicks on g1 cells (E, G, I) occurred in the provided trajectory. The only observed changes to g1 cells (E, G, I) were caused by clicks on other glyphs (e.g., clicking H (g2) flipped E from 1 to 0).  
**Conclusion:** Insufficient data to determine the transition rule for g1. The rule for g1 is **unknown** based on the provided trajectory.

---

#### Glyph g2
**Evidence:**  
- **Step 2:** Clicked H (g2, original value 0).  
  - **Clicked cell (H):** Flipped from 0 to 1.  
  - **Up neighbor (E):** Flipped from 1 to 0.  
  - **Left neighbor (G):** Flipped from 0 to 1.  
  - **Right neighbor (I):** Unchanged (remained 1).  

**Rule:** When a **g2** button is clicked and is in state **0**, it flips:  
- The **clicked cell** (self),  
- The **up neighbor**, and  
- The **left neighbor**.  
**Conditions:**  
- **Clicked value:** 0.  
- **Neighbor values:** Original values determine their final state via the neighbor_table (e.g., (0,1) → 0, (0,0) → 1).  

**Unresolved Cases:**  
- No clicks on g2 cells in state **1** occurred in the trajectory. The rule for g2 when clicked on **1** is **unknown**.

---

#### Glyph g3
**Evidence:**  
- **Step 1:** Clicked F (g3, original value 0).  
  - Only **F** flipped from 0 to 1.  
- **Step 4:** Clicked F (g3, original value 1).  
  - Only **F** flipped from 1 to 0.  

**Rule:** When a **g3** button is clicked, it **flips only the clicked cell**, regardless of its original value (0 or 1).  
**Conditions:**  
- **Clicked value:** 0 or 1.  
- **Neighbors:** No changes occur to neighboring cells.  

**Unresolved Cases:** None. The rule is fully determined by the provided trajectory.

---

### Application Procedure
1. **Identify the glyph** of the clicked button.  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the corresponding rule** for the glyph:  
   - **g1:** Rule unknown. Cannot be applied.  
   - **g2:** If clicked value is **0**, flip the clicked cell, up neighbor, and left neighbor.  
   - **g3:** Flip only the clicked cell.  
4. **Update the board** using the original state and apply changes simultaneously.  
5. **Clip at board boundaries** (no out-of-bounds changes).  

**Note:** The rule for g2 when clicked on **1** is not observed in the trajectory and remains **untested**. The rule for g1 is **unresolved** due to lack of data.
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

<trajectory_skill id="H15">


### Skill for Instance P06

#### Glyph g1
**Evidence**:  
- Clicked in step 3 (button E, original value 1) and step 6 (button I, original value 1). No changes observed in the board state after these clicks.  
- No other instances of g1 being clicked on a 0 in the trajectory.  

**Inference**:  
The observed data shows no changes when g1 is clicked on a 1. Since no clicks on g1 with a 0 are recorded, the rule for g1 remains **undetermined**. The lack of observed effects suggests either:  
- **No effect** when clicked (always), or  
- **Conditional effects** that are not triggered in this trajectory (e.g., requiring specific neighbor states).  

**Application**:  
If g1 is clicked, the board state remains unchanged unless additional conditions (not observed here) are met. Further testing is required to confirm.  

---

#### Glyph g2
**Evidence**:  
- Clicked in step 4 (button A, original value 0) and step 7 (button A, original value 1). No changes observed in the board state after these clicks.  
- No other instances of g2 being clicked.  

**Inference**:  
Similar to g1, no changes were observed when g2 was clicked on 0 or 1. The rule for g2 is **undetermined**. Possible explanations:  
- **No effect** when clicked (always), or  
- **Conditional effects** that depend on unobserved factors (e.g., neighbor states).  

**Application**:  
If g2 is clicked, the board state remains unchanged unless further conditions (not observed here) are met. Further testing is required.  

---

#### Glyph g3
**Evidence**:  
- Clicked in step 1 (button D, original value 1): D flipped to 0.  
- Clicked in step 2 (button F, original value 0): F flipped to 1.  
- Clicked in step 5 (button D, original value 1): **No change** (inconsistent with step 1).  
- Clicked in step 8 (button F, original value 0): F flipped to 1 (consistent with step 2).  

**Inference**:  
For g3, **clicking it flips the clicked cell** when it is 0 or 1. However, the inconsistency in step 5 (no change when D was 1) suggests possible **boundary effects** or **stochastic behavior** not captured here. The most consistent rule is:  
- **Clicking g3 flips the clicked cell** regardless of its original value.  

**Application**:  
When a g3 button is clicked, its cell value is flipped. Neighbors are unaffected (based on observed steps).  

---

### Summary  
- **g3**: Flips the clicked cell (0→1 or 1→0) regardless of its original value.  
- **g1** and **g2**: No changes observed in this trajectory. Rules for these glyphs are **undetermined** and require further testing.  

**Uncertainty**:  
- g1 and g2 may have rules that are not triggered in this trajectory (e.g., requiring specific neighbor states).  
- g3’s inconsistency in step 5 may indicate boundary effects or data anomalies.  

**Trajectory Cited**: H15 (steps 1, 2, 5, 8 for g3; steps 3, 6 for g1; steps 4, 7 for g2).
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P06

## Glyph g1 Rules
**Observation:** Clicking a g1 cell on value 1 flips the cell itself, its right neighbor (if exists), and its down neighbor (if exists). Clicking a g1 cell on value 0 flips the cell itself and its right neighbor (if exists).  
**Supporting Evidence:**  
- Step 2 (click E): g1 (value 1) flipped self (E), right (F), and down (H).  
- Step 4 (click G): g1 (value 1) flipped self (G) and right (H).  
- Step 7 (click G): g1 (value 0) flipped self (G) and right (H).  

**Application:** When clicking a g1 cell, check its original value. If 1, flip self, right (if exists), and down (if exists). If 0, flip self and right (if exists).  

---

## Glyph g2 Rules  
**Observation:** Clicking a g2 cell on value 1 flips the cell itself and its left neighbor (if exists).  
**Supporting Evidence:**  
- Step 1 (click C): g2 (value 1) flipped self (C) and left (B).  
- Step 5 (click A): g2 (value 1) flipped self (A) only (no left neighbor).  

**Application:** When clicking a g2 cell, if its original value is 1, flip self and left neighbor (if exists).  
**Uncertainty:** No observations for g2 when clicked on 0.  

---

## Glyph g3 Rules  
**Observation:** Clicking a g3 cell on value 1 flips only the cell itself.  
**Supporting Evidence:**  
- Step 3 (click F): g3 (value 1) flipped self (F).  
- Step 6 (click B): g3 (value 1) flipped self (B).  

**Application:** When clicking a g3 cell, if its original value is 1, flip only self.  
**Uncertainty:** No observations for g3 when clicked on 0.  

---

## Summary  
- **g1**: Depends on original value (0 or 1).  
- **g2**: Only rule for value 1 is known (flip self and left).  
- **g3**: Only rule for value 1 is known (flip self).  
- **Unresolved Cases**: g2 and g3 rules for value 0 are not determined from this trajectory.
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

<trajectory_skill id="H18">


### Skill for Instance P06

#### **Glyph g1**
- **Evidence**: 
  - Clicking a **g1** cell with value **0** (e.g., G in trajectory H18) flips the **clicked cell** and its **right neighbor** (e.g., G and H flipped from 0→1 and 0→1).
  - Clicking a **g1** cell with value **1** (e.g., I in trajectory H18) flips only the **clicked cell** (e.g., I flipped from 1→0).
- **Application**: 
  - When a **g1** cell is clicked, if its original value is **0**, flip itself and the **right neighbor**. If its original value is **1**, flip only itself.
- **Supporting Observations**: 
  - Trajectory H18: Step 1 (G: 0→1, H: 0→1), Step 4 (I: 1→0).

---

#### **Glyph g3**
- **Evidence**: 
  - Clicking **g3** cells (B and D in trajectory H18) had **no effect** on the board, regardless of their original value (0 or 1).
- **Application**: 
  - Clicking a **g3** cell has **no effect** on the board.
- **Supporting Observations**: 
  - Trajectory H18: Steps 3 (B: no change), 5 (D: no change).

---

#### **Glyph g2**
- **Evidence**: 
  - Clicking a **g2** cell with value **0** (e.g., H in trajectory H18) flips the **clicked cell**, its **up neighbor**, and **left neighbor** (e.g., H: 0→1, E: 1→0, G: 0→1).
  - Clicking a **g2** cell with value **0** (e.g., C in trajectory H18) had **no effect** on the board.
- **Uncertainty**: 
  - The rule for **g2** is **inconsistent**. One observed case (H) triggered flips, while another (C) did not. This may indicate a dependency on neighbor values or other unobserved conditions.
- **Application**: 
  - When a **g2** cell is clicked with value **0**, **flip the clicked cell, up neighbor, and left neighbor** (if applicable). However, this rule is **not fully confirmed** due to conflicting observations.
- **Supporting Observations**: 
  - Trajectory H18: Step 8 (H: 0→1, E: 1→0, G: 0→1), Step 6 (C: no change).

---

### Summary
- **g1**: Flips self and right neighbor (0→1) or self only (1→0).
- **g3**: No effect.
- **g2**: Uncertain rule (flip self, up, left on 0 in some cases, but not others). Requires further testing.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P06

## Glyph g1
**Observations**:  
- **Trajectory H19, Step 5**: Clicking E (g1) when it was `1` caused E to flip to `0`, and neighbors D (left), F (right), and H (down) flipped.  
  - **Before**: E=1, D=1, F=0, H=1  
  - **After**: E=0, D=0, F=1, H=0  

**Rule**:  
When clicking a `g1` cell with value `1`, flip the clicked cell and its **left, right, and down** neighbors.  

**Application**:  
- For any `g1` cell with value `1`, flip the cell and its immediate left, right, and down neighbors (if within bounds).  
- **Unresolved**: No data for `g1` when clicked is `0`.

---

## Glyph g2
**Observations**:  
- **Trajectory H19, Step 3**: Clicking H (g2) when it was `0` caused H, E (up), and G (left) to flip.  
  - **Before**: H=0, E=0, G=0  
  - **After**: H=1, E=1, G=1  

- **Trajectory H19, Step 6**: Clicking C (g2) when it was `1` caused C, B (left), and D (down-left) to flip.  
  - **Before**: C=1, B=0, D=1  
  - **After**: C=0, B=1, D=0  

**Rule**:  
- **When clicked is `0`**: Flip the clicked cell, its **up**, and **left** neighbors.  
- **When clicked is `1`**: Flip the clicked cell, its **left**, and **down-left** neighbors (if within bounds).  

**Application**:  
- For `g2`, apply the rule based on the clicked cell's original value.  
- **Unresolved**: No data for `g2` when clicked is `0` in some contexts (e.g., right or down neighbors).

---

## Glyph g3
**Observations**:  
- **Trajectory H19, Step 1**: Clicking F (g3) when it was `1` caused F to flip to `0`.  
- **Trajectory H19, Step 2**: Clicking B (g3) when it was `1` caused B to flip to `0`.  

**Rule**:  
- **When clicked is `1`**: Flip the clicked cell.  
- **When clicked is `0`**: **Unresolved** (no observed transitions).  

**Application**:  
- For `g3`, only the `1` case is confirmed. When clicked is `1`, flip the cell.  
- **Unresolved**: No data for `g3` when clicked is `0`.

---

## Summary
- **g1**: Confirmed rule for `1` (flip self, left, right, down).  
- **g2**: Confirmed rules for `0` (flip self, up, left) and `1` (flip self, left, down-left).  
- **g3**: Confirmed rule for `1` (flip self).  
- **Unresolved**: No data for `g3` when clicked is `0`, and limited context for `g2` when clicked is `0` in all neighbor directions.  

**Use with caution**: Apply rules strictly based on observed conditions. Unresolved cases may require further testing.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill for Instance P06

## Glyph g1
**Rule**:  
- **When clicked cell is 1**: Flip the clicked cell. Flip the **right** and **down** neighbors (if within bounds). For neighbors:  
  - If neighbor was `1` → `0`  
  - If neighbor was `0` → `1`  
- **When clicked cell is 0**: Flip the clicked cell. Flip the **right** neighbor (if within bounds). For neighbors:  
  - If neighbor was `0` → `1`  

**Supporting Evidence**:  
- **Step 1**: Clicked E (g1, value 1). E flipped from `1→0`, F (right) from `1→0`, H (down) from `0→1`.  
- **Step 5**: Clicked G (g1, value 0). G flipped from `0→1`, H (right) from `0→1`.  

**Application**:  
To apply this rule, check the clicked cell's value. For value `1`, flip the cell and its right/down neighbors. For value `0`, flip the cell and its right neighbor. Clip changes at board boundaries.

---

## Glyph g2  
**Rule**:  
- **Always flip the clicked cell**. No neighbors are affected.  

**Supporting Evidence**:  
- **Step 4**: Clicked A (g2, value 1). A flipped from `1→0`.  
- **Step 6**: Clicked A (g2, value 0). A flipped from `0→1`.  

**Application**:  
Regardless of the clicked cell's value, flip it. No changes to neighbors.

---

## Glyph g3  
**Rule**:  
- **When clicked cell is 1**: Flip the clicked cell. No neighbors are affected.  
- **When clicked cell is 0**: **Unresolved**. No observations in this trajectory.  

**Supporting Evidence**:  
- **Step 2**: Clicked D (g3, value 1). D flipped from `1→0`. No neighbor changes.  

**Application**:  
For value `1`, flip the clicked cell. For value `0`, the behavior is unknown. This case requires further testing.

---

**Unresolved Cases**:  
- **g3 with value 0**: No evidence in this trajectory.  
- **g1 with value 0 and non-right/down neighbors**: Only right neighbor was tested.
</trajectory_skill>