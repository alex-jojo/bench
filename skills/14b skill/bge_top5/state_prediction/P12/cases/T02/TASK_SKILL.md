<trajectory_skill id="H01">


### Skill for Instance P12

#### Glyph g1
**Evidence**:  
- **Step 1**: Clicking **B (g1)** on **0** flipped **B**, **C**, and **E**.  
  - Original state: `001010010` → After: `010000010`.  
  - **B (0→1)**, **C (1→0)**, **E (1→0)**.  
- **Step 4**: Clicking **F (g1)** on **0** flipped **F** only.  
  - Original state: `111000010` → After: `111001010`.  
  - **F (0→1)**, **I (0→0)** (no change).  

**Inference**:  
- When **g1** is clicked on **0**, it flips the **clicked cell** and its **right neighbor** (if in bounds). The **down neighbor** may be flipped in some cases (e.g., Step 1), but this is inconsistent.  
- **Uncertainty**: The rule for **g1** appears inconsistent between Step 1 and Step 4. The **down neighbor** (E in Step 1, I in Step 4) is flipped in Step 1 but not in Step 4. This may suggest a boundary condition or an untested rule.  

**Application**:  
- Clicking **g1** on **0** flips the **clicked cell** and its **right neighbor** (if in bounds).  
- **Unresolved**: Whether the **down neighbor** is also flipped depends on untested scenarios.  

---

#### Glyph g2
**Evidence**:  
- **Step 3**: Clicking **A (g2)** on **0** flipped **A** only.  
  - Original state: `011000010` → After: `111000010`.  
  - **A (0→1)**, others unchanged.  

**Inference**:  
- When **g2** is clicked on **0**, it flips **only the clicked cell**.  
- No neighbors are affected.  

**Application**:  
- Clicking **g2** on **0** flips **only the clicked cell**.  

---

#### Glyph g3
**Evidence**:  
- **Step 2**: Clicking **C (g3)** on **0** flipped **C** only.  
  - Original state: `010000010` → After: `011000010`.  
  - **C (0→1)**, others unchanged.  

**Inference**:  
- When **g3** is clicked on **0**, it flips **only the clicked cell**.  
- No neighbors are affected.  

**Application**:  
- Clicking **g3** on **0** flips **only the clicked cell**.  

---

### Summary of Rules
- **g1**:  
  - **0 →** Flip **clicked cell** and **right neighbor** (if in bounds).  
  - **1 →** Unobserved; requires further testing.  
  - **Uncertainty**: Inconsistent behavior with **down neighbor** in Step 1 vs. Step 4.  
- **g2**:  
  - **0 →** Flip **only clicked cell**.  
- **g3**:  
  - **0 →** Flip **only clicked cell**.  

**Note**: The observed inconsistency in **g1**'s behavior (e.g., Step 1 vs. Step 4) suggests that boundary conditions or untested scenarios may affect the rule. Further data is needed to confirm whether the **down neighbor** is always flipped or only in specific contexts.
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Instance P12

## Glyph g1
**Rule:** Clicking a **g1** cell:
- If the cell is **1** before the click, **only the clicked cell flips** (0→1 or 1→0).
- If the cell is **0** before the click, **no evidence exists** in this trajectory to determine the behavior. (No g1 cell was clicked on 0 in the observed steps.)

**Evidence:**  
- **Step 4:** Clicking I (g1, value 1) flipped only I (from 1→0).  
- **Uncertainty:** No observed clicks on g1 cells with value 0. Cannot confirm behavior for 0.

---

## Glyph g2
**Rule:** Clicking a **g2** cell:
- If the cell is **1** before the click, **flip the clicked cell and its up and left neighbors** (if within bounds).
- If the cell is **0** before the click, **only the clicked cell flips**.

**Evidence:**  
- **Step 1:** Clicking E (g2, value 1) flipped E (1→0), B (1→0), and D (1→0).  
- **Step 5:** Clicking D (g2, value 0) flipped only D (0→1).  
- **Step 7:** Clicking D (g2, value 1) flipped D (1→0) and A (1→0) (up neighbor).  
- **Consistency:** The rule holds for both 0 and 1 states.

---

## Glyph g3
**Rule:** Clicking a **g3** cell:
- If the cell is **0** before the click, **only the clicked cell flips**.
- If the cell is **1** before the click, **no evidence exists** in this trajectory to determine the behavior. (No g3 cell was clicked on 1 in the observed steps.)

**Evidence:**  
- **Step 2:** Clicking G (g3, value 0) flipped only G (0→1).  
- **Step 3:** Clicking C (g3, value 0) flipped only C (0→1).  
- **Uncertainty:** No observed clicks on g3 cells with value 1. Cannot confirm behavior for 1.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the corresponding rule**:
   - **g1**: Flip only the clicked cell if it was 1.  
   - **g2**: Flip the clicked cell and its **up** and **left** neighbors (if within bounds) if it was 1; flip only the clicked cell if it was 0.  
   - **g3**: Flip only the clicked cell if it was 0.  
4. **Clip changes at board boundaries** (ignore out-of-bounds neighbors).  
5. **Update all cells simultaneously** based on the original board state.  

**Note:** For g1 and g3, behavior when clicked on 0 or 1 (respectively) is **unconfirmed** due to lack of evidence in this trajectory. Use these rules with caution for such cases.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance P12

#### **Glyph g1**
- **Observations**: No recorded clicks on any g1 buttons (B, F, I) in the trajectory.
- **Inference**: The transition rules for g1 cannot be determined from the provided trajectory. Insufficient evidence to infer any rule.
- **Application**: Not applicable. Requires further data to define.

#### **Glyph g2**
- **Observations**:
  - **Step 2**: Clicked E (g2, value 0). Only the clicked cell (E) flipped from 0 to 1.
  - **Step 3**: Clicked E (g2, value 1). The clicked cell (E) flipped from 1 to 0. Neighbors B (up) and D (left) flipped from 1 to 0.
  - **Step 5**: Clicked A (g2, value 1). Only the clicked cell (A) flipped from 1 to 0 (no up or left neighbors to affect).
- **Inference**:
  - When a g2 cell is **0**, only the clicked cell flips.
  - When a g2 cell is **1**, the clicked cell flips, and its **up** and **left** neighbors (if they exist) also flip.
- **Application**:
  - Click a g2 cell. If it is 0, flip only the cell. If it is 1, flip the cell and its up and left neighbors (clip at board boundaries).

#### **Glyph g3**
- **Observations**:
  - **Step 1**: Clicked C (g3, value 0). Only the clicked cell (C) flipped from 0 to 1.
  - **Step 4**: Clicked G (g3, value 0). No changes occurred.
- **Inference**:
  - When a g3 cell is **0**, it flips **only itself** if the **down-right** neighbor exists (e.g., C has no down-right neighbor, so only itself flips). If the down-right neighbor is out of bounds (e.g., G), no changes occur.
  - No evidence for g3 when clicked on 1.
- **Application**:
  - Click a g3 cell. If it is 0, flip only the cell **and its down-right neighbor** if that neighbor exists. If the down-right neighbor is out of bounds, only the cell may flip (or none, as in step 4).

---

### **Unresolved Cases**
- **g1**: No data in the trajectory to infer rules.
- **g3 when clicked on 1**: No recorded clicks on g3 cells with value 1. Cannot determine behavior.
- **g2 when clicked on 1 with non-1 neighbors**: No examples where g2 neighbors are 0 when clicked on 1. Rule for neighbor flips is inferred from 1→0 transitions.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P12

#### Glyph g1
**Evidence:**
- **Step 2 (click I):** I (g1, value 1) flipped to 0. No other changes.  
- **Step 5 (click B):** B (g1, value 0) flipped to 1, and its down neighbor E (g2, value 1) flipped to 0.  

**Rule:**  
When clicking a **g1** cell:  
- If the clicked cell was **1**, only the clicked cell flips.  
- If the clicked cell was **0**, the clicked cell and its **down** neighbor both flip.  

**Application:**  
Identify the clicked cell's value. If it's **0**, flip the clicked cell and its down neighbor (if within bounds). If it's **1**, flip only the clicked cell.

---

#### Glyph g2  
**Evidence:**  
No clicks on **g2** cells (A, D, E) in the trajectory. Their values changed only via neighboring g1/g3 clicks.  

**Rule:**  
**Unresolved.** No observations in this trajectory provide evidence for g2's transition rules.  

**Application:**  
Cannot determine g2's rules from this data. Further observations involving g2 clicks are required.

---

#### Glyph g3  
**Evidence:**  
- **Step 1 (click H):** H (g3, value 1) flipped to 0. No other changes.  
- **Step 3 (click G):** G (g3, value 0) flipped to 1. No other changes.  
- **Step 4 (click C):** C (g3, value 1) flipped to 0. No other changes.  

**Rule:**  
When clicking a **g3** cell, **only the clicked cell flips**, regardless of its original value (0 or 1).  

**Application:**  
Flip the clicked cell's value. Neighbors remain unchanged.

---

### Summary  
- **g1** and **g3** rules are supported by trajectory observations.  
- **g2** rules are **unknown** due to no clicks on g2 cells in the provided data.  
- Always apply rules using the **original board state** and **clip at boundaries**.  
- **Trajectory H13** confirms g1's conditional neighbor effect and g3's self-only flip.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance P12

#### **Glyph g1**  
**Evidence**:  
- **Step 3 (H19)**: Clicked F (g1) when it was 1. After the click, F (cell 6) flipped from 1 to 0, and I (cell 9, directly below F) flipped from 0 to 1.  
**Rule**: When a **g1** cell is clicked and its value is **1**, it flips itself and the cell **directly below** (if within bounds).  

#### **Glyph g2**  
**Evidence**:  
- **Step 1 (H19)**: Clicked E (g2) when it was 1. E (cell 5) flipped from 1 to 0, and D (cell 4, to the left of E) flipped from 1 to 0.  
- **Step 2 (H19)**: Clicked D (g2) when it was 0. D (cell 4) flipped from 0 to 1, and A (cell 1, directly above D) flipped from 0 to 1.  
- **Step 7 (H19)**: Clicked E (g2) when it was 0. E (cell 5) flipped from 0 to 1, and B (cell 2, directly above E) and D (cell 4, directly to the left of E) both flipped from 0 to 1.  
**Rule**:  
- When a **g2** cell is clicked and its value is **1**, it flips itself and the **cell to the left** (if within bounds).  
- When a **g2** cell is clicked and its value is **0**, it flips itself and **all existing neighbors above and to the left** (if within bounds).  

#### **Glyph g3**  
**Evidence**:  
- **Step 5 (H19)**: Clicked G (g3) when it was 1. G (cell 7) flipped from 1 to 0. No other cells changed.  
**Rule**: When a **g3** cell is clicked and its value is **1**, it flips **only itself**. No evidence exists for when a **g3** cell is clicked with value **0**.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule** for that glyph:  
   - **g1**: If the clicked cell is 1, flip itself and the cell **directly below**.  
   - **g2**: If the clicked cell is 1, flip itself and the **cell to the left** (if exists). If the clicked cell is 0, flip itself and **all existing neighbors above and to the left** (if exist).  
   - **g3**: If the clicked cell is 1, flip only itself.  
4. **Clip changes at board boundaries** (e.g., no flip for cells at the top or left edge when required).  
5. **Apply changes simultaneously** using the original board state.  

**Uncertainties**:  
- **g3** has no observed behavior when clicked with value 0.  
- **g2** rules for 1-value clicks may vary with position (e.g., direction of neighbors), but the observed data supports the above interpretation.
</trajectory_skill>