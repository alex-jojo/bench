<trajectory_skill id="H01">


# Provisional Skill for Instance P05

## Glyph g1: Toggle Self and Cell Below  
**Supporting Evidence**:  
- **Step 5**: Clicking **F** (g1, value 0) toggled **F** (from 0→1) and **I** (from 0→1).  
- **Step 7**: Clicking **H** (g1, value 1) toggled **H** (from 1→0) with no change to cells below (out of bounds).  

**Application Procedure**:  
When clicking a **g1** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. If the cell is not in the bottom row, toggle the cell directly below.  

**Unresolved Cases**:  
- No observed examples of g1 toggling differently for 0 vs. 1. The rule assumes uniform behavior, but this is not definitively proven by the data.

---

## Glyph g2: Toggle Self Only  
**Supporting Evidence**:  
- **Step 2**: Clicking **G** (g2, value 0) toggled **G** (0→1).  
- **Step 3**: Clicking **C** (g2, value 1) toggled **C** (1→0).  
- **Step 4**: Clicking **G** (g2, value 1) toggled **G** (1→0).  

**Application Procedure**:  
When clicking a **g2** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. No other cells are affected.  

**Unresolved Cases**:  
- No observed examples of g2 affecting neighbors. The rule assumes self-only toggling, but this is not definitively proven by the data.

---

## Glyph g3: Toggle Self and Cell to the Right  
**Supporting Evidence**:  
- **Step 1**: Clicking **E** (g3, value 1) toggled **E** (1→0) and **F** (0→1).  
- **Step 6**: Clicking **D** (g3, value 0) toggled **D** (0→1) and **E** (0→1).  

**Application Procedure**:  
When clicking a **g3** cell:  
1. Toggle the clicked cell (regardless of its value).  
2. If the cell is not in the rightmost column, toggle the cell directly to the right.  

**Unresolved Cases**:  
- No observed examples of g3 toggling differently for 0 vs. 1. The rule assumes uniform behavior, but this is not definitively proven by the data.

---

## Summary  
The rules are derived from observed transitions in trajectory **H01**. While the data supports the described behavior for each glyph, the possibility of value-dependent neighbor effects (as mentioned in the task) remains untested. The rules apply to this instance and may generalize to other boards.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs in Instance P05

---

#### **Glyph g1**
- **Observed Rule**: When a **g1** button is clicked and the cell is **1**, it toggles **itself** and the **cell directly below** (if within bounds).  
- **Evidence**:  
  - In trajectory **H02**, clicking **B (g1)** (which was **1**) changed **B → 0** and **E → 1** (cell below B).  
- **Unresolved Cases**:  
  - The rule for **g1** when clicked on **0** is **untested**. No observations exist for this scenario.  
  - The rule does not specify behavior at board boundaries (e.g., clicking a bottom-row cell).  

---

#### **Glyph g2**
- **Observed Rule**: When a **g2** button is clicked and the cell is **1**, it toggles **itself**.  
- **Evidence**:  
  - In trajectory **H02**, clicking **C (g2)** (which was **1**) changed **C → 0**. No other cells were affected.  
- **Unresolved Cases**:  
  - The rule for **g2** when clicked on **0** is **untested**.  
  - No observations of boundary effects (e.g., corner or edge cells).  

---

#### **Glyph g3**
- **Observed Rule**:  
  - If the clicked **g3** cell is **0**, toggle **itself** and the **cell to the right** (if within bounds).  
  - If the clicked **g3** cell is **1**, toggle **itself** and the **cell diagonally above-right** (if within bounds).  
- **Evidence**:  
  - **Clicking I (g3)** (value **0**): I → 1 (no right neighbor, so only self).  
  - **Clicking D (g3)** (value **1**): D → 0 and **B (diagonally above-right)** → 0.  
  - **Clicking E (g3)** (value **0**): E → 1 and **F (right)** → 1.  
- **Unresolved Cases**:  
  - The rule for **g3** when clicked on **1** at the top-right corner (e.g., cell **I**) is **untested** (no diagonal above-right cell exists).  
  - No observations for **g3** clicked on **1** in the top row or rightmost column.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s value** (0 or 1) **before** the click.  
3. **Apply the rule**:  
   - **g1**: If value is **1**, toggle self and the cell directly below.  
   - **g2**: If value is **1**, toggle self.  
   - **g3**:  
     - If value is **0**, toggle self and the cell to the right.  
     - If value is **1**, toggle self and the cell diagonally above-right.  
4. **Clip changes at board boundaries** (no out-of-bounds toggles).  
5. **Apply all changes simultaneously** based on the original board state.  

---

### **Notes on Uncertainty**
- Rules for **g1** and **g2** when clicked on **0** are **untested** in this trajectory.  
- **g3** rules at board edges (e.g., top-right corner) are **untested**.  
- The skill assumes the observed patterns generalize to other boards, but **no claims of "always" or "never"** are made for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


# Provisional Skill for Instance P05

## Glyph g2 Transition Rule
**Observations**:  
- Clicking **g2** (buttons A, C, G) toggles the cell itself regardless of its initial value (0 or 1).  
  - Example 1: Clicking A (value 1) in step 1 of trajectory H03 changed A from 1 → 0.  
  - Example 2: Clicking C (value 0) in step 3 of H03 changed C from 0 → 1.  
- **No neighboring cells** are affected by clicking g2.  

**Application**:  
When a g2 cell is clicked, toggle its value (0 ↔ 1) **only**. This rule applies at all board boundaries (e.g., clicking a corner g2 cell only toggles itself).

---

## Glyph g3 Transition Rule  
**Observations**:  
- Clicking **g3** (buttons D, E, I) toggles the cell itself **and the cell to its right** (if within bounds).  
  - Example 1: Clicking D (value 0) in step 2 of H03 toggled D (0 → 1) and E (0 → 1).  
  - Example 2: Clicking E (value 1) in step 4 of H03 toggled E (1 → 0) and F (0 → 1).  
  - Example 3: Clicking I (value 1) in step 5 of H03 toggled I (1 → 0) (no cell to the right exists).  

**Application**:  
When a g3 cell is clicked, toggle its value (0 ↔ 1) and the cell **immediately to its right** (if that cell exists). This applies even if the clicked cell was 0 or 1.

---

## Glyph g1 Transition Rule  
**Observations**:  
- No recorded attempts in trajectory H03 clicked any g1 cells (buttons B, F, H).  
- **No evidence** to infer g1's transition rule.  

**Application**:  
The behavior of g1 is **untested** in this trajectory. Additional observations are required to determine its rules.

---

## Summary  
- **g2**: Toggle self only.  
- **g3**: Toggle self and cell to the right.  
- **g1**: Rules unknown (no data in this trajectory).  

**Unresolved Cases**:  
- g1's behavior remains undetermined.  
- The rules apply **independently** of the goal and remaining clicks.  
- All changes are applied **simultaneously** using the original board state.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P05: Glyph Transition Rules

## Glyph g1 (e.g., B, F, H)
**Observation:** Clicking **F (g1, state 0)** in step 3 of trajectory H04 flipped **F** (cell itself) and **I** (cell directly below).  
**Rule:** When a **g1** cell is clicked and is in state **0**, it flips the **cell itself** and the **cell directly below** (row+1, same column).  
**Unresolved:** No observations of g1 clicked on **1**. Cannot confirm if the rule differs for state 1.

---

## Glyph g2 (e.g., A, C, G)
**Observation:** Clicking **G (g2, state 0)** in step 2 and **G (g2, state 1)** in step 5 of trajectory H04 both flipped **G** (cell itself).  
**Rule:** When a **g2** cell is clicked, it always flips the **cell itself**, regardless of its state (0 or 1).  
**Unresolved:** No evidence of differing behavior for state 0 vs. 1; rule appears consistent.

---

## Glyph g3 (e.g., D, E, I)
**Observation:** Clicking **E (g3, state 1)** in step 1 and **E (g3, state 0)** in step 4 of trajectory H04 both flipped **E** (cell itself) and **F** (cell to the right).  
**Rule:** When a **g3** cell is clicked, it always flips the **cell itself** and the **cell to the right** (same row, column+1), regardless of its state (0 or 1).  
**Unresolved:** No evidence of boundary effects (e.g., rightmost column) in this instance.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's state (0 or 1)** before the click.
3. **Apply the rule**:
   - **g1 (0):** Flip the cell and the cell directly below.
   - **g2:** Flip the cell itself.
   - **g3:** Flip the cell and the cell to the right.
4. **Clip changes at board boundaries** (e.g., no cell below a bottom-row g1, no cell to the right of a rightmost-column g3).
5. **Update the board state** simultaneously using the original pre-click state.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance P05

#### Glyph g2 Transition Rule
**Observations:**
- Clicking a g2 cell toggles its value (0→1 or 1→0) **without affecting neighboring cells**.
- **Evidence from Trajectory H05:**
  - Step 1: Clicking **C (g2)** (value 0) changes it to **1** (no other cells change).
  - Step 4: Clicking **C (g2)** (value 1) changes it to **0** (no other cells change).
  - Step 5: Clicking **A (g2)** (value 0) changes it to **1** (no other cells change).
  - Step 6: Clicking **G (g2)** (value 1) changes it to **0** (no other cells change).

**Application:**  
When a g2 cell is clicked, its value is flipped (0↔1). No other cells are modified. This rule applies regardless of the cell's position or neighboring states.

---

#### Glyph g3 Transition Rule
**Observations:**
- Clicking a g3 cell **with value 1** toggles itself and the cell **immediately to the right** (if within bounds).
- **Evidence from Trajectory H05:**
  - Step 2: Clicking **D (g3)** (value 1) toggles **D→0** and **E→1**.
  - Step 3: Clicking **E (g3)** (value 1) toggles **E→0** and **F→0**.
  - **Boundary Behavior:** If the clicked g3 cell is in the rightmost column (e.g., F or I), only the cell itself is toggled (no right neighbor).

**Application:**  
When a g3 cell is clicked:
1. If the cell is **1**, toggle itself and the cell to the right (if it exists).
2. If the cell is **0**, no changes occur (untested possibility; no evidence of other behavior).

---

#### Glyph g1 Transition Rule
**Observations:**
- **No clicks on g1 cells (B, F, H) are recorded** in the provided trajectory.
- **No evidence** exists to determine g1's transition rules from this data.

**Application:**  
The rules for g1 are **undetermined** based on the current observations. Further testing on g1 cells is required to infer their behavior.

---

### Summary
- **g2:** Toggle the clicked cell's value (0↔1) only.
- **g3:** Toggle the clicked cell and the cell to the right (if in bounds), but only if the clicked cell is **1**.
- **g1:** Rules are **untested** in this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


# Provisional Skill for Instance P05

## Glyph g1 (buttons B, H)
**Evidence**:  
- **Step 2**: Clicking B (g1=1) flipped B (1→0) and E (0→1).  
- **Step 4**: Clicking H (g1=0) flipped H (0→1) with no other changes.  

**Rule**:  
When a g1 cell is clicked:  
- If the cell is **1**, flip itself and the cell **below** (if in bounds).  
- If the cell is **0**, flip only itself.  

**Application**:  
Identify the clicked cell's value. If 1, flip it and the cell directly below. If 0, flip only the clicked cell. Clip at board boundaries.  

---

## Glyph g3 (buttons D, E, F, I)  
**Evidence**:  
- **Step 1**: Clicking D (g3=0) flipped D (0→1) and E (1→0).  
- **Step 3**: Clicking I (g3=1) flipped I (1→0) with no other changes.  

**Rule**:  
When a g3 cell is clicked:  
- If the cell is **0**, flip itself and the cell **to the right** (if in bounds).  
- If the cell is **1**, flip only itself.  

**Application**:  
Identify the clicked cell's value. If 0, flip it and the cell to the right. If 1, flip only the clicked cell. Clip at board boundaries.  

---

## Glyph g2 (buttons A, C, G)  
**Observation**:  
No clicks on g2 cells in the provided trajectory.  

**Rule**:  
**Unobserved**. No evidence from this trajectory to determine g2's behavior.  

**Application**:  
Cannot infer rules for g2 from this data. Further observations are required.  

---

## Summary  
- **g1 and g3** have conditional rules based on the clicked cell's value (0 or 1).  
- **g2** remains undetermined in this context.  
- All changes occur simultaneously using the original board state.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for Instance P05

## Glyph g1 Transition Rule
**Observations:**
- Clicking **g1** on a **0** toggles the clicked cell and the cell **directly below** it (if within bounds).  
  - Example: In trajectory H07, clicking **B (g1)** (0) toggled **B** and **E**. Clicking **F (g1)** (0) toggled **F** and **I**.  
- **Unobserved Case:** Clicking **g1** on a **1** (e.g., if F were 1 and clicked) may toggle itself and the cell **above** it, but this is untested.  

**Application Procedure:**
1. Check the value of the clicked cell before the click.
2. If **0**, toggle the clicked cell and the cell **directly below** (if within bounds).
3. If **1**, the rule is **unconfirmed** (no evidence in this trajectory).

---

## Glyph g2 Transition Rule
**Observations:**
- Clicking **g2** toggles **only the clicked cell**, regardless of its initial value (0 or 1).  
  - Example: In trajectory H07, clicking **A (g2)** (1) toggled **A**. Clicking **C (g2)** (0) toggled **C**.  

**Application Procedure:**
1. Toggle the clicked cell **unconditionally** (no dependency on its value).

---

## Glyph g3 Transition Rule
**Observations:**
- Clicking **g3** on a **0** toggles the clicked cell and the cell **to the right** (if within bounds).  
  - Example: In trajectory H07, clicking **D (g3)** (0) toggled **D** and **E**.  
- Clicking **g3** on a **1** toggles **only the clicked cell**.  
  - Example: Clicking **I (g3)** (1) toggled **I** only.  

**Application Procedure:**
1. Check the value of the clicked cell before the click.
2. If **0**, toggle the clicked cell and the cell **to the right** (if within bounds).
3. If **1**, toggle the clicked cell **only**.

---

## Notes on Boundary Conditions
- Changes are **clipped at board boundaries** (e.g., clicking the rightmost cell toggles only itself for g3).
- All changes are applied **simultaneously** using the **original board state** before the click.
- **No chained clicks** are triggered by a single action.  

**Unresolved Cases:**
- The effect of clicking **g1** on a **1** is **untested** in this trajectory. Alternative rules (e.g., toggling itself and the cell above) remain possible.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P05

#### **g1 Transition Rule**
**Observations**:  
- Clicking **H (g1)** when its value was **1** toggled it to **0** (step 3).  
- Clicking **H (g1)** when its value was **0** had **no effect** (step 3).  

**Rule**:  
- When a **g1** cell is clicked:  
  - If its value is **1**, toggle the cell itself.  
  - If its value is **0**, do nothing.  

**Application**:  
- For any **g1** cell, check its pre-click value. If **1**, flip it; otherwise, leave it unchanged.  

---

#### **g2 Transition Rule**  
**Observations**:  
- Clicking **A (g2)** when its value was **1** toggled it to **0** (step 2).  
- Clicking **G (g2)** when its value was **0** toggled it to **1** (step 5).  

**Rule**:  
- When a **g2** cell is clicked, **always toggle the cell itself**, regardless of its pre-click value.  

**Application**:  
- For any **g2** cell, flip its value (0→1 or 1→0) upon clicking.  

---

#### **g3 Transition Rule**  
**Observations**:  
- Clicking **E (g3)** when its value was **1** toggled **E** and its right neighbor **F** (step 1).  
- Clicking **I (g3)** when its value was **0** toggled **I** itself (step 4).  

**Rule**:  
- When a **g3** cell is clicked:  
  - If its value is **1**, toggle the cell and its **right neighbor** (if within bounds).  
  - If its value is **0**, toggle the cell itself.  

**Application**:  
- For **g3**, check the pre-click value:  
  - **1**: Flip the cell and its right neighbor (if column < 3).  
  - **0**: Flip the cell itself.  

---

### **Unresolved Cases**  
- **g3** behavior when clicked on a **1** in column 3 (no right neighbor) is untested. The rule assumes it would toggle only the cell itself in such a case, but this has not been verified.  
- **g1** behavior when clicked on a **1** in boundary positions (e.g., column 1) is not tested, but the rule applies to all cells.  

### **Evidence Summary**  
- **g1**: Confirmed by steps 3 (H:1→0, H:0→0).  
- **g2**: Confirmed by steps 2 (A:1→0) and 5 (G:0→1).  
- **g3**: Confirmed by steps 1 (E:1→0, F:1→0) and 4 (I:0→1).  

This skill is derived from trajectory **H08** and applies to any board with glyphs **g1**, **g2**, or **g3**.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles **itself** and the **cell directly below** (if within bounds).  
**Evidence**:  
- **Trajectory H09, Step 2**: Clicking **H (g1)** (value `1`) toggled **H** from `1` → `0`. No cell below, so only H changed.  
- **Trajectory H09, Step 4**: Clicking **B (g1)** (value `1`) toggled **B** from `1` → `0` and **E (directly below)** from `0` → `1`.  
- **Trajectory H09, Step 5**: Clicking **F (g1)** (value `0`) toggled **F** from `0` → `1` and **I (directly below)** from `1` → `0`.  

**Unresolved Cases**:  
- No observation of clicking a g1 cell with value `0`. Whether the rule applies symmetrically (e.g., toggling neighbors when the cell is `0`) remains untested.

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell toggles **only itself**, regardless of its current state.  
**Evidence**:  
- **Trajectory H09, Step 1**: Clicking **C (g2)** (value `0`) toggled **C** from `0` → `1`.  
- **Trajectory H09, Step 3**: Clicking **C (g2)** (value `1`) toggled **C** from `1` → `0`.  

**Unresolved Cases**:  
- No observation of g2 cells affecting neighbors. The rule assumes no neighbor interaction, but this is not confirmed by other data.

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell toggles **itself** and the **cell to the right** (if within bounds).  
**Evidence**:  
- **Trajectory H09, Step 6**: Clicking **D (g3)** (value `1`) toggled **D** from `1` → `0` and **E (to the right)** from `1` → `0`.  

**Unresolved Cases**:  
- Only one observation exists. Clicking a g3 cell with value `0` (and whether it affects the right neighbor) is untested.

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell’s state** (0 or 1) **before** the click.  
3. **Apply the rule**:  
   - **g1**: Toggle the clicked cell and the cell directly below (if within bounds).  
   - **g2**: Toggle only the clicked cell.  
   - **g3**: Toggle the clicked cell and the cell to the right (if within bounds).  
4. **Clip changes at board boundaries** (no out-of-bounds updates).  
5. **Apply all changes simultaneously** using the original board state before the click.  

**Note**: These rules are inferred from the trajectory **H09** and may not account for unobserved scenarios (e.g., g1/g3 clicks on 0s, or edge cases like clicking the rightmost or bottommost cells).
</trajectory_skill>

<trajectory_skill id="H10">


# Provisional Skill for Instance P05

## Glyph g1 (Buttons B, F, H)
**Rule**: Clicking a g1 button toggles the clicked cell and the cell directly below it (if within bounds).  
**Evidence**:  
- In trajectory H10, clicking **F** (g1, position (2,3)) toggled **F** (from 0→1) and **I** (directly below, from 0→1).  
- No other g1 clicks in the trajectory, but this pattern aligns with the rule.  
**Unresolved**: Whether g1 affects other cells (e.g., diagonally) or only the cell below.  

## Glyph g2 (Buttons A, C, G)
**Rule**: Clicking a g2 button toggles the clicked cell itself.  
**Evidence**:  
- In trajectory H10, clicking **G** (g2, position (3,1)) toggled **G** (from 1→0).  
- Clicking **A** (g2, position (1,1)) toggled **A** (from 1→0).  
**Unresolved**: Whether g2 affects neighboring cells under different conditions (e.g., if the cell was 0).  

## Glyph g3 (Buttons D, E, I)
**Rule**: Clicking a g3 button toggles the clicked cell itself.  
**Evidence**:  
- In trajectory H10, clicking **I** (g3, position (3,3)) toggled **I** (from 1→0).  
**Unresolved**: Whether g3 affects adjacent cells under different conditions (e.g., if the cell was 0).  

## Application Procedure
1. **For g1**: When a g1 button is clicked, toggle its cell and the cell directly below (if in bounds).  
2. **For g2/g3**: When a g2 or g3 button is clicked, toggle only the clicked cell.  
3. **Simultaneity**: All changes are applied based on the original board state before the click.  

**Limitations**:  
- g1's rule is inferred from a single example.  
- g2 and g3 rules are supported by observed toggles but lack examples where the cell was 0.  
- No evidence for chained effects or boundary clipping beyond observed cases.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance P05

#### Glyph g1
**Observed Rule:**  
Clicking a **g1** cell when it is **1** flips the clicked cell and the cell **directly below** it. If the clicked cell is **0**, the behavior is **untested**, as no such case was observed in the trajectory.  

**Evidence:**  
- **Step 1:** Clicking **B** (g1, value 1) flipped **B** (from 1→0) and **E** (from 0→1).  
- **Step 2:** Clicking **F** (g1, value 1) flipped **F** (from 1→0) and **I** (from 1→0).  

**Application:**  
To apply this rule, check the value of the clicked **g1** cell. If it is **1**, flip the clicked cell and the cell directly below (if within bounds). If the cell is **0**, the rule is **not confirmed**.  

---

#### Glyph g2
**Observed Rule:**  
Clicking a **g2** cell when it is **1** flips the clicked cell and the cell **directly to the right**. If the clicked cell is **0**, the behavior is **untested**.  

**Evidence:**  
- **Step 3:** Clicking **G** (g2, value 1) flipped **G** (from 1→0) and **H** (from 1→0).  
- **Step 5:** Clicking **G** (g2, value 1) flipped **G** (from 1→0) but **H** remained unchanged (conflict with earlier evidence).  

**Application:**  
To apply this rule, check the value of the clicked **g2** cell. If it is **1**, flip the clicked cell and the cell to the right (if within bounds). The discrepancy in **Step 5** suggests this rule may not be universally reliable, but it is the best-supported hypothesis.  

---

#### Glyph g3
**Observed Rule:**  
Clicking a **g3** cell when it is **1** flips the clicked cell and the cell **directly to the right**. If the clicked cell is **0**, the behavior is **untested**.  

**Evidence:**  
- **Step 4:** Clicking **D** (g3, value 1) flipped **D** (from 1→0) and **E** (from 1→0).  
- **Step 7:** Clicking **I** (g3, value 1) flipped **G** (from 1→0) but **I** remained unchanged (conflict with earlier evidence).  

**Application:**  
To apply this rule, check the value of the clicked **g3** cell. If it is **1**, flip the clicked cell and the cell to the right (if within bounds). The discrepancy in **Step 7** indicates uncertainty, but this is the most consistent pattern observed.  

---

### Summary of Uncertainties  
- **g1 (0):** No observed cases where a **g1** cell was **0** and clicked.  
- **g2 (0):** No observed cases where a **g2** cell was **0** and clicked.  
- **g3 (0):** No observed cases where a **g3** cell was **0** and clicked.  
- **g2 and g3:** Conflicting results in **Step 5** (g2) and **Step 7** (g3) suggest that the rules may depend on additional factors (e.g., neighboring cell states), but these are not confirmed by the data.  

This skill applies to the observed trajectory but may require refinement with additional data.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Instance P05: Glyph Transition Rules

## Glyph g1 (Buttons B, F, H)
**Observed Rule:**  
When a **g1** cell is **1** before the click, it toggles to **0**, and the cell **directly below** (same column, row+1) toggles.  
- **Evidence:**  
  - Step 3: Clicking **B** (g1) at value `1` toggled **B** to `0` and **E** (below B) from `0` to `1`.  
- **Unconfirmed Cases:**  
  - No observations of **g1** cells with value `0` being clicked.  

**Application:**  
If a **g1** cell is `1` and clicked, toggle it and the cell below (if within bounds). If the cell is `0`, behavior is **unknown**.

---

## Glyph g2 (Buttons A, C, G)
**Observed Rule:**  
When a **g2** cell is **1** before the click, it toggles to **0**. **No neighboring cells** are affected.  
- **Evidence:**  
  - Step 1: Clicking **A** (g2) at value `1` toggled **A** to `0`.  
  - Step 6: Clicking **C** (g2) at value `1` toggled **C** to `0`.  
- **Unconfirmed Cases:**  
  - No observations of **g2** cells with value `0` being clicked.  

**Application:**  
If a **g2** cell is `1` and clicked, toggle it alone. If the cell is `0`, behavior is **unknown**.

---

## Glyph g3 (Buttons D, E, F, I)
**Observed Rule:**  
- If a **g3** cell is **0** before the click, it toggles to **1** (no neighbors affected).  
- If a **g3** cell is **1** before the click, it toggles to **0**, and the cell **to the right** (same row, column+1) toggles. If the right cell is out of bounds, only the clicked cell toggles.  
- **Evidence:**  
  - Step 2: Clicking **I** (g3) at `0` toggled it to `1`.  
  - Step 4: Clicking **D** (g3) at `1` toggled **D** to `0` and **E** (right of D) from `1` to `0`.  
  - Step 5: Clicking **I** (g3) at `1` toggled it to `0` (no right neighbor to affect).  
- **Unconfirmed Cases:**  
  - No observations of **g3** cells with value `0` in positions where a right neighbor exists (e.g., **F** or **E**).  

**Application:**  
- If a **g3** cell is `0`, toggle it alone.  
- If a **g3** cell is `1`, toggle it and the cell to the right (if within bounds).  

---

## Summary of Uncertainty
- **g1** and **g2** rules for `0`-valued cells are **untested**.  
- **g3** rules for `0`-valued cells in positions with right neighbors (e.g., **F**, **E**) are **untested**.  
- All rules are derived from **trajectory H12**, which does not include repeated clicks or alternative scenarios.  

**Use this skill to predict board transitions for new boards, but note that untested cases may require further validation.**
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance P05

#### **Glyph g2**
- **Observed Rule**: Clicking a **g2** cell toggles its value (0 → 1 or 1 → 0) **independently of its current state**.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking G (g2, value 0) → toggled to 1.  
  - **Step 3**: Clicking G (g2, value 1) → toggled to 0.  
  - **Step 4**: Clicking A (g2, value 1) → toggled to 0.  
  - **Step 8**: Clicking A (g2, value 0) → toggled to 1.  
- **Application**: When a **g2** cell is clicked, **only that cell** is toggled. No neighboring cells are affected.  

---

#### **Glyph g1**
- **Observed Rule**: Clicking a **g1** cell that is **0** toggles it to **1**.  
- **Supporting Evidence**:  
  - **Step 5**: Clicking B (g1, value 0) → toggled to 1.  
  - **Step 6**: Clicking H (g1, value 0) → toggled to 1.  
- **Untested Possibility**: The effect of clicking a **g1** cell that is **1** is not observed in the trajectory.  
- **Application**: When a **g1** cell is clicked, **only that cell** is toggled **if it is 0**. The effect for **g1** cells with value **1** remains **unconfirmed**.  

---

#### **Glyph g3**
- **Observed Rule**: Clicking a **g3** cell that is **1** toggles it to **0**.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking D (g3, value 1) → toggled to 0.  
- **Untested Possibility**: The effect of clicking a **g3** cell that is **0** is not observed in the trajectory.  
- **Application**: When a **g3** cell is clicked, **only that cell** is toggled **if it is 1**. The effect for **g3** cells with value **0** remains **unconfirmed**.  

---

### Notes
- **Boundary Clipping**: All changes are applied **simultaneously** using the original board state. Neighboring cells are **not affected** in the observed cases.  
- **Unresolved Cases**:  
  - **g1** (value 1) and **g3** (value 0) transitions are **untested**.  
  - The rules for **g1** and **g3** may involve neighbor interactions when clicked on **1** or **0**, but this is **not confirmed** by the provided data.  
- **Generalization**: The rules for **g2** are **fully confirmed** and can be applied to other boards. For **g1** and **g3**, only the **observed transitions** are reliable.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P05

## Glyph g1
**Evidence**:  
- Clicking **g1** when the cell is **0** flips only itself (e.g., step 2: clicking H (0) → H becomes 1).  
- Clicking **g1** when the cell is **1** flips itself and a neighbor:  
  - **Left neighbor** if the cell is in column 2 (e.g., step 4: clicking B (1) → B and A flipped).  
  - **Below neighbor** if the cell is in column 3 (e.g., step 3: clicking F (1) → F and I flipped).  

**Application**:  
When clicking a **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, flip it and the cell to its **left** (if column 2) or **below** (if column 3).  

**Unresolved**:  
No evidence for g1 behavior when the cell is 0 in other positions (e.g., column 1 or 3).  

---

## Glyph g2  
**Evidence**:  
- Clicking **g2** always flips the clicked cell, regardless of its initial value (e.g., step 5: clicking G (1) → G becomes 0; step 6: clicking C (0) → C becomes 1).  

**Application**:  
When clicking a **g2** cell, flip it.  

**Unresolved**:  
No evidence for neighbor changes; rule is strictly self-flip.  

---

## Glyph g3  
**Evidence**:  
- Clicking **g3** when the cell is **1** flips it and the **right neighbor** (e.g., step 1: clicking E (1) → E and F flipped; step 7: clicking D (1) → D and E flipped).  

**Application**:  
When clicking a **g3** cell:  
- If the cell is **1**, flip it and the cell to its **right**.  
- If the cell is **0**, the effect is **untested** (no observations in this trajectory).  

**Unresolved**:  
No evidence for g3 behavior when the cell is **0**.  

---

### Summary of Rules  
- **g1**:  
  - **0**: Flip self.  
  - **1**: Flip self and left (column 2) or below (column 3).  
- **g2**: Always flip self.  
- **g3**:  
  - **1**: Flip self and right.  
  - **0**: Unknown (no data).  

**Trajectory IDs**: H14.  
**Limitations**:  
- g1 and g3 neighbor rules inferred from limited examples; may not generalize.  
- g3's 0-case rule is untested.
</trajectory_skill>

<trajectory_skill id="H15">


# Provisional Skill for Instance P05

## Glyph g1
**Rule**: Clicking a **g1** cell flips the cell itself and the cell **directly below** it (if within board boundaries).  
**Evidence**:  
- **Trajectory H15, Step 1**: Clicked **B** (g1, value 1). Original state: `011100011` → After: `001110011`.  
  - **B** flipped from 1→0.  
  - **E** (directly below B) flipped from 0→1.  
- **Trajectory H15, Step 3**: Clicked **B** (g1, value 0). Original state: `001110001` → After: `011100001`.  
  - **B** flipped from 0→1.  
  - **E** (directly below B) flipped from 1→0.  

**Unresolved**: No data on g1 when clicked on a cell with no cell below (e.g., row 3). However, the observed rule applies to both row 1 and row 3 (H15, Step 2: clicking **H** (g1, value 1) only flipped **H** itself, as no cell below exists).

---

## Glyph g2
**Rule**: **No observed data**.  
**Evidence**: No clicks on **g2** cells (A, C, G) in the trajectory.  
**Unresolved**: Cannot infer any transition rule for g2. Further observations are required.

---

## Glyph g3
**Rule**: Clicking a **g3** cell flips the cell itself.  
**Evidence**:  
- **Trajectory H15, Step 4**: Clicked **I** (g3, value 1). Original state: `011100001` → After: `011100000`.  
  - **I** flipped from 1→0.  

**Unresolved**: Only one observation. No data on g3 when clicked on a 0 or when neighbors are affected. The rule may involve additional conditions (e.g., flipping neighbors), but this is untested.

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Apply the corresponding rule**:  
   - **g1**: Flip the clicked cell and the cell directly below (if in bounds).  
   - **g3**: Flip the clicked cell (current evidence).  
   - **g2**: No known rule; skip.  
3. **Update the board** using the original state before the click.  
4. **Clip changes** at board boundaries (no out-of-bound flips).  

**Note**: Rules apply independently of goals. Unobserved cases (e.g., g2, g3 with 0 value) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H16">


# Provisional Skill for Instance P05

## Glyph g1 Transition Rule
**Observations:**  
- In trajectory H16, clicking H (g1, 0) toggles H and G (left neighbor).  
- No evidence for g1 when clicked on 1.  

**Rule:**  
When a **g1** cell is clicked:  
- If the cell is **0**, toggle itself and the **left neighbor** (if it exists).  
- If the cell is **1**, **untested** (no observed data).  

**Application:**  
- Clicking a g1 cell at position (row, column) with value 0 toggles itself and the cell at (row, column-1).  
- Do not trigger chained clicks or apply changes beyond the board boundaries.

---

## Glyph g2 Transition Rule  
**Observations:**  
- In trajectory H16:  
  - Clicking C (g2, 1) toggles C and B (left neighbor).  
  - Clicking A (g2, 0) toggles only A (no left neighbor exists).  

**Rule:**  
When a **g2** cell is clicked:  
- If the cell is **0**, toggle **only itself**.  
- If the cell is **1**, toggle itself and the **left neighbor** (if it exists).  

**Application:**  
- Clicking a g2 cell at position (row, column):  
  - If value is 0: toggle only itself.  
  - If value is 1: toggle itself and (row, column-1).  
- Clip at board boundaries (e.g., column 1 has no left neighbor).  

---

## Glyph g3 Transition Rule  
**Observations:**  
- In trajectory H16:  
  - Clicking E (g3, 0) toggles E and F (right neighbor).  
  - Clicking D (g3, 1) toggles D and E (left neighbor).  

**Rule:**  
When a **g3** cell is clicked:  
- If the cell is **0**, toggle itself and the **right neighbor** (if it exists).  
- If the cell is **1**, toggle itself and the **left neighbor** (if it exists).  

**Application:**  
- Clicking a g3 cell at position (row, column):  
  - If value is 0: toggle itself and (row, column+1).  
  - If value is 1: toggle itself and (row, column-1).  
- Clip at board boundaries (e.g., column 3 has no right neighbor).  

---

## Unresolved Cases  
- **g1 when clicked on 1**: No observed data.  
- **g2/g3 when clicked on 0 or 1 in edge positions**: Rules are consistent with observations but require further testing for edge cases (e.g., column 1 for g2/g3).  

**Note:** These rules are derived from trajectory H16 and apply to the original board state. Changes are applied simultaneously and clipped at boundaries.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance P05

#### Glyph g1 Transition Rules
**Observed Behavior:**
- **When clicked on 0:** Toggles the clicked cell and the cell directly below it.  
  - Example: Step 1 (clicking B, g1, 0) toggles B (0→1) and E (1→0).  
  - Example: Step 3 (clicking F, g1, 0) toggles F (0→1) and I (0→1).  

- **When clicked on 1:**  
  - **Inconsistent behavior observed:**  
    - Step 5 (clicking H, g1, 1) toggles H (1→0) and the cell to the right (I, 1→0).  
    - Step 6 (clicking B, g1, 1) toggles B (1→0) and the cell below (E, 1→0).  
  - **Unresolved Case:** The rule for g1 when clicked on 1 is not fully determined. The examples suggest directionality (e.g., toggling "right" or "below"), but this depends on position, which may not be generalizable. Further data is needed to confirm.  

#### Glyph g2 Transition Rules
**Observed Behavior:**
- **When clicked on 0:** Toggles the clicked cell itself.  
  - Example: Step 2 (clicking A, g2, 0) toggles A (0→1) with no other changes.  

- **When clicked on 1:** No observations.  
  - **Unresolved Case:** The rule for g2 when clicked on 1 is untested.  

#### Glyph g3 Transition Rules
**Observed Behavior:**
- **When clicked on 0:** Toggles the clicked cell and the cell to the right.  
  - Example: Step 4 (clicking D, g3, 0) toggles D (0→1) and E (0→1).  

- **When clicked on 1:** No observations.  
  - **Unresolved Case:** The rule for g3 when clicked on 1 is untested.  

---

### Application Procedure
1. **For g1:**  
   - If the clicked cell is **0**, toggle it and the cell directly below.  
   - If the clicked cell is **1**, apply the rule based on position (e.g., toggle the cell and the cell to the right if in row 3, or below if in row 1). **Note:** This is speculative and requires further validation.  

2. **For g2:**  
   - If the clicked cell is **0**, toggle it alone.  
   - If the clicked cell is **1**, no action is defined (untested).  

3. **For g3:**  
   - If the clicked cell is **0**, toggle it and the cell to the right.  
   - If the clicked cell is **1**, no action is defined (untested).  

---

### Notes on Uncertainty
- The g1 rule for 1-state clicks is **unresolved** due to conflicting observations (toggling "below" vs. "right").  
- g2 and g3 rules for 1-state clicks are **untested** in this trajectory.  
- All changes are applied **simultaneously** using the original board state.  
- **Boundary clipping** applies: e.g., clicking a cell on the rightmost column (e.g., I) would not toggle a cell beyond the board.
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P05

## Glyph g1
**Rule**: When a cell with glyph g1 is clicked and its value is 0, toggle the cell itself and the cell directly below it (if within bounds). If the cell is on the bottom row, only toggle itself.  
**Evidence**:  
- Step 5: Clicking F (g1) when it was 0 toggled F (from 0→1) and I (from 0→1) below.  
- Step 6: Clicking B (g1) when it was 0 toggled B (from 0→1) and E (from 0→1) below.  
**Unresolved**: No observed behavior for g1 when clicked on a 1.  

## Glyph g2  
**Rule**: When a cell with glyph g2 is clicked, toggle the cell itself regardless of its current value.  
**Evidence**:  
- Step 2: Clicking G (g2) when it was 0 toggled G (from 0→1).  
- Step 4: Clicking G (g2) when it was 1 toggled G (from 1→0).  
- Step 7: Clicking A (g2) when it was 0 toggled A (from 0→1).  
- Step 8: Clicking C (g2) when it was 1 toggled C (from 1→0).  
**Unresolved**: No edge cases (e.g., board boundaries) tested for g2.  

## Glyph g3  
**Rule**: When a cell with glyph g3 is clicked and its value is 1, toggle the cell itself and the cell directly to the right (if within bounds). If the cell is on the rightmost column, only toggle itself.  
**Evidence**:  
- Step 1: Clicking E (g3) when it was 1 toggled E (from 1→0) and F (from 0→1) to the right.  
- Step 3: Clicking I (g3) when it was 1 toggled I (from 1→0) only (no cell to the right).  
**Unresolved**: No observed behavior for g3 when clicked on a 0.  

## Application Procedure  
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Check the cell’s value before the click.  
3. Apply the corresponding rule for the glyph and value.  
4. For toggles, ensure changes are applied simultaneously using the original board state.  
5. Clip changes at board boundaries (e.g., no cell below bottom row, no cell right of column 3).  

**Note**: Rules are inferred from the trajectory H18. Unresolved cases (e.g., g1/g3 on 1, g3 on 0) require further testing.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P05

## Glyph g1
**Rule:** Clicking a g1 cell toggles itself and the cell directly below (same column, row+1) **regardless of its value (0 or 1)**.

**Supporting Evidence:**
- **Step 2:** Clicking F (g1, value 0) toggles F (row 2, column 3) and I (row 3, column 3).
- **Step 4:** Clicking B (g1, value 1) toggles B (row 1, column 2) and E (row 2, column 2).
- **Step 7:** Clicking F (g1, value 1) toggles F (row 2, column 3) and I (row 3, column 3).

**Application:** When clicking a g1 cell, toggle the cell itself and the cell directly below it (if within bounds).

---

## Glyph g2
**Rule:** Clicking a g2 cell toggles **itself** if its value is **0**. If its value is **1**, the rule is **uncertain** due to conflicting observations:
- **Step 5:** Clicking C (g2, value 1) toggles A (row 1, column 1).
- **Step 8:** Clicking C (g2, value 1) toggles C itself (no change to A).

**Supporting Evidence:**
- **Step 1:** Clicking G (g2, value 0) toggles G (row 3, column 1).
- **Step 6:** Clicking A (g2, value 0) toggles A (row 1, column 1).

**Unresolved Case:** Clicking a g2 cell with value 1 may toggle either itself or the mirrored cell in the same row (e.g., column 1 ↔ column 3 in row 1/3). This requires further data to confirm.

**Application:** When clicking a g2 cell:
- If it is **0**, toggle itself.
- If it is **1**, the effect is **uncertain**—toggle itself or the mirrored cell in the same row (e.g., A ↔ C for row 1, G ↔ I for row 3).

---

## Glyph g3
**Rule:** Clicking a g3 cell toggles **itself** **regardless of its value (0 or 1)**.

**Supporting Evidence:**
- **Step 3:** Clicking I (g3, value 1) toggles I (row 3, column 3).

**Unresolved Case:** No observation of clicking a g3 cell with value 0. The rule for value 0 is **unconfirmed**.

**Application:** When clicking a g3 cell, toggle itself (no neighbor changes).

---

## Summary of Unresolved Cases
- **g2 (1):** Uncertain whether clicking a g1 toggles itself or the mirrored cell in the same row.
- **g3 (0):** No observed behavior; rule for value 0 is unconfirmed.

**Note:** This skill is based on the provided trajectory and does not assume behavior beyond the observed data.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance P05

#### Glyph g1
**Observations**:  
- In trajectory H20, clicking button **H** (g1, value 1) changed it to 0. No other g1 cells were clicked in this trajectory.  

**Supported Rule**:  
When a **g1 cell is 1** before being clicked, it **flips to 0**.  

**Application**:  
- Clicking a g1 cell with value 1 toggles it to 0.  
- **Uncertainty**: No evidence exists for what happens when a g1 cell is 0. This case remains untested.  

---

#### Glyph g2
**Observations**:  
- In trajectory H20, clicking **G** (g2, value 0) toggled it to 1.  
- Clicking **C** (g2, value 1) toggled it to 0.  
- Clicking **G** (g2, value 1) toggled it to 0.  

**Supported Rule**:  
When a **g2 cell is clicked**, its value **toggles** (0 → 1, 1 → 0).  

**Application**:  
- Clicking any g2 cell always flips its value.  
- **Boundary Handling**: Changes are applied to the original board state, and no neighboring cells are affected.  

---

#### Glyph g3
**Observations**:  
- No g3 cells were clicked in trajectory H20.  

**Supported Rule**:  
**No evidence** is available to infer a transition rule for g3 from this trajectory.  

**Application**:  
- The behavior of g3 cells remains **untested** in this context.  

---

### Summary of Applicability  
- **g1**: Only confirmed for cells with value 1.  
- **g2**: Fully determined; toggles the clicked cell.  
- **g3**: No data; rule unknown.  

**Unresolved Cases**:  
- g1 when value is 0.  
- g3 in all scenarios.  

**Trajectory Cited**: H20.
</trajectory_skill>