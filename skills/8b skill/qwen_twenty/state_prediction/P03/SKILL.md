<trajectory_skill id="H01">


### Skill for P03: Transition Rules for Glyphs g1, g2, g3

---

#### **Glyph g1**  
**Rule**: Clicking a cell with glyph `g1` toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- **Step 3**: Clicking `I` (g1, value 1) changed it to 0.  
- **Step 5**: Clicking `H` (g1, value 1) changed it to 0.  
- **No neighboring cell changes** observed.  
**Application**:  
- If a `g1` cell is 0, clicking it sets it to 1.  
- If a `g1` cell is 1, clicking it sets it to 0.  
**Unresolved**:  
- The problem's note about neighboring cells is untested here. No evidence of adjacent cell changes for `g1`.

---

#### **Glyph g2**  
**Rule**: Clicking a cell with glyph `g2` toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- **Step 4**: Clicking `C` (g2, value 0) changed it to 1.  
- **No neighboring cell changes** observed.  
**Application**:  
- If a `g2` cell is 0, clicking it sets it to 1.  
- If a `g2` cell is 1, clicking it sets it to 0.  
**Unresolved**:  
- Similar to `g1`, no evidence of neighboring cell effects.

---

#### **Glyph g3**  
**Rule**: Clicking a cell with glyph `g3` toggles its value (0 → 1, 1 → 0).  
**Evidence**:  
- **Step 1**: Clicking `E` (g3, value 1) changed it to 0.  
- **Step 2**: Clicking `G` (g3, value 0) changed it to 1.  
- **Step 6**: Clicking `G` (g3, value 1) changed it to 0.  
- **Step 7**: Clicking `D` (g3, value 1) changed it to 0.  
**Application**:  
- If a `g3` cell is 0, clicking it sets it to 1.  
- If a `g3` cell is 1, clicking it sets it to 0.  
**Unresolved**:  
- The problem's note about neighboring cells is untested here. No evidence of adjacent cell changes for `g3`.

---

### **Key Observations**  
1. **Consistent Toggle Rule**: All glyphs (`g1`, `g2`, `g3`) follow the same rule: clicking toggles the cell's value.  
2. **No Neighboring Cell Effects**: No changes to adjacent cells were observed in this trajectory, despite the problem's note about differing effects based on cell state.  
3. **Untested Possibilities**:  
   - The note about neighboring cells affecting based on cell state remains untested for all glyphs.  
   - Other glyphs or board configurations may involve neighboring cell interactions, but this trajectory does not confirm them.  

### **Application Procedure**  
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Check Value**: Note the cell's value before the click.  
3. **Toggle Value**: Change the cell's value to the opposite (0 → 1, 1 → 0).  
4. **No Adjacent Changes**: Do not modify neighboring cells.  

This skill applies universally to all glyphs and boards in the instance, based on the observed transitions. Unresolved cases involving neighboring cells require further evidence.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill Output

#### **Glyph Transition Rules**

**g1 (Button B, H, I):**  
- **Rule:** Clicking toggles the cell itself.  
- **Evidence:**  
  - Clicking B (initial 0 → 1), then clicking I (initial 0 → 1) both toggled themselves.  
  - Clicking B again (after being 1 → 0) toggled itself.  
- **Applicability:** Always toggles the clicked cell, regardless of its state.  

**g2 (Button C, F):**  
- **Rule:** Clicking a g2 cell that is **1** toggles itself and the **left neighbor**.  
- **Evidence:**  
  - Clicking C (initial 1 → 0) toggled itself and B (from 1 → 0).  
- **Unresolved Cases:**  
  - Behavior when g2 is **0** is unknown (no recorded steps).  

**g3 (Button D, E, G):**  
- **Rule:** Clicking toggles the cell itself.  
- **Evidence:**  
  - Clicking G (initial 0 → 1), then D (initial 1 → 0) both toggled themselves.  
- **Applicability:** Always toggles the clicked cell, regardless of its state.  

---

#### **Application Procedure**  
1. **For g1 or g3:**  
   - Clicking toggles the clicked cell.  
   - Example: Clicking B (g1) toggles B.  
2. **For g2 (when 1):**  
   - Clicking toggles the clicked cell and its **left neighbor**.  
   - Example: Clicking C (g2, 1) toggles C and B.  
   - **Note:** If g2 is 0, the rule is **untested** and may differ.  

---

#### **Uncertainties**  
- **g2 (0 state):** No evidence exists to determine the transition rule for g2 when it is 0.  
- **Boundary Effects:** The rules assume adjacency (up/down/left/right), but no steps test edge cells (e.g., A, I, D, G).  

This skill applies to the given instance and is based on the observed trajectory. Alternative rules may exist for untested cases.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance P03

#### **Glyph Transition Rules**
Each glyph (g1, g2, g3) follows a consistent rule: **clicking a cell toggles its value (0 ↔ 1)**. This rule applies universally for all glyphs, regardless of their original state (0 or 1). The rule is applied simultaneously across the board using the state before the click, and neighboring cells are unaffected unless explicitly defined by the rule (which is not the case here).

---

### **Glyph-Specific Rules and Evidence**

#### **g1 (Buttons: B, H, I)**
- **Rule**: Clicking a g1 cell toggles its value.
- **Evidence**: 
  - **Step 1**: Clicking B (g1, value 0) toggled it to 1. No other cells changed.
  - **No other g1 clicks** in the trajectory, but the single example aligns with the rule.

#### **g2 (Buttons: A, C, F)**
- **Rule**: Clicking a g2 cell toggles its value.
- **Evidence**:
  - **Step 3**: Clicking F (g2, value 0) toggled it to 1.
  - **Step 8**: Clicking A (g2, value 1) toggled it to 0.
  - **No neighboring changes** observed, consistent with the rule.

#### **g3 (Buttons: D, E, G)**
- **Rule**: Clicking a g3 cell toggles its value.
- **Evidence**:
  - **Step 2**: Clicking D (g3, value 1) toggled it to 0.
  - **Step 4**: Clicking E (g3, value 1) toggled it to 0.
  - **Step 5**: Clicking D (g3, value 0) toggled it to 1.
  - **Step 6**: Clicking G (g3, value 0) toggled it to 1.
  - **No neighboring changes** observed, consistent with the rule.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.
2. **Check its current value** (0 or 1).
3. **Toggle the value** of the clicked cell (0 ↔ 1).
4. **Do not alter neighboring cells** unless explicitly defined by additional rules (not observed in this instance).
5. **Apply all changes simultaneously** using the original board state.

---

### **Unresolved Cases**
- **Neighboring cell interactions**: The trajectory provides no evidence of neighboring cells being affected by clicks, so the rules do not include such effects. This remains untested and could vary in other instances.
- **Boundary conditions**: The rule assumes all cells are valid; no explicit handling of board edges is observed in the data.

---

### **Summary**
The skill is based on the observed pattern that **clicking any cell toggles its value**, regardless of glyph. This rule is consistent across all glyphs and steps in the trajectory. Neighboring cells and boundary conditions remain untested.
</trajectory_skill>

<trajectory_skill id="H04">


# Provisional Skill for Instance P03

## Glyph Transition Rules

### g1
**Rule**: Clicking a g1 cell toggles its own value (0 ↔ 1).  
**Evidence**:  
- Step 2: Clicking B (g1, 0) → B becomes 1.  
- Step 3: Clicking B (g1, 1) → B becomes 0.  
- Step 6: Clicking H (g1, 1) → H becomes 0.  
**Application**: Toggle the clicked g1 cell’s value. No neighboring cells are affected.  

### g2
**Rule**: Clicking a g2 cell toggles its own value (0 ↔ 1).  
**Evidence**:  
- Step 1: Clicking A (g2, 0) → A becomes 1.  
- Step 4: Clicking A (g2, 1) → A becomes 0.  
**Application**: Toggle the clicked g2 cell’s value. No neighboring cells are affected.  

### g3
**Rule**: Clicking a g3 cell toggles its own value (0 ↔ 1).  
**Evidence**:  
- Step 5: Clicking E (g3, 0) → E becomes 1.  
**Application**: Toggle the clicked g3 cell’s value. No neighboring cells are affected.  

## Unresolved Cases
- **Neighboring Cell Effects**: The recorded trajectory does not show any changes to neighboring cells when glyphs are clicked. This suggests either:  
  1. The rules do not involve neighboring cells (confirmed by evidence).  
  2. The trajectory lacks steps where neighboring effects occur (uncertain).  
- **Boundary Conditions**: The rules assume clipping at board boundaries, but no steps involve edge cells (e.g., A, C, G, I) being clicked.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph (g1/g2/g3) of the clicked cell.  
2. **Check Current Value**: Note the cell’s value (0 or 1) before clicking.  
3. **Toggle Value**: Change the cell’s value to 1 if it was 0, or 0 if it was 1.  
4. **Preserve Others**: Leave all other cells unchanged.  

**Note**: This skill assumes no neighboring interactions. If future steps involve neighboring changes, the rules may require refinement.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill for P03: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**: Clicking a g1 cell toggles its own value.  
**Evidence**:  
- Step 7: Clicking H (g1, value 0) toggled it to 1.  
- No other g1 clicks are observed, but this single example supports the rule.  
**Application**: Clicking any g1 cell flips its value.  

## Glyph g2
**Rule**: Clicking a g2 cell toggles its own value.  
**Evidence**:  
- Step 3: Clicking F (g2, value 0) toggled it to 1.  
- Step 5: Clicking A (g2, value 1) toggled it to 0.  
- Step 6: Clicking F (g2, value 0) toggled it to 1.  
**Application**: Clicking any g2 cell flips its value.  

## Glyph g3
**Rule**: Clicking a g3 cell toggles its own value.  
**Evidence**:  
- Step 1: Clicking G (g3, value 1) toggled it to 0.  
- Step 2: Clicking D (g3, value 1) toggled it to 0.  
- Step 4: Clicking D (g3, value 0) toggled it to 1.  
**Application**: Clicking any g3 cell flips its value.  

## Unresolved Cases
- **Value Dependency**: The problem states that the effect depends on the value before the click, but no observed transitions show this. For example, clicking a g1 cell with value 1 (if it existed) might behave differently, but no evidence is provided.  
- **Boundary Behavior**: No steps involve edge cells with neighbors outside the grid, so boundary rules remain untested.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Toggle Value**: Flip the value of the clicked cell.  
3. **Boundary Handling**: If the cell is on the edge, only valid neighbors (within the 3x3 grid) are affected (though no observed examples exist).  

**Note**: This skill assumes that clicking a cell toggles its value regardless of its prior state. The problem's mention of value-dependent effects remains unverified in this trajectory.
</trajectory_skill>

<trajectory_skill id="H06">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Buttons: B, H, I)
**Rule**: Clicking a g1 cell toggles itself if it was 0. If it was 1, it toggles itself and adjacent cells.  
**Evidence**:  
- Clicking **I** (initially 0) toggled itself to 1 (step 3).  
- No evidence for g1 cells with value 1.  
**Uncertainty**: The behavior when g1 is 1 is untested.  

---

## Glyph g2 (Buttons: A, C, F)
**Rule**: Clicking a g2 cell toggles itself and adjacent cells if it was 1. If it was 0, it toggles only itself.  
**Evidence**:  
- Clicking **F** (initially 1) toggled itself, E, and C (step 1).  
- Clicking **A** (initially 0) toggled itself (step 4).  
- Clicking **F** (initially 0) toggled itself (step 5).  
**Uncertainty**: No conflicting evidence; rules are fully supported.  

---

## Glyph g3 (Buttons: D, E, G)
**Rule**: Clicking a g3 cell toggles itself if it was 1. If it was 0, it toggles itself and adjacent cells.  
**Evidence**:  
- Clicking **E** (initially 1) toggled itself (step 2).  
- No evidence for g3 cells with value 0.  
**Uncertainty**: The behavior when g3 is 0 is untested.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before clicking.  
3. **Apply the rule**:  
   - **g1**: Toggle itself (if 0) or itself + adjacent cells (if 1).  
   - **g2**: Toggle itself + adjacent cells (if 1) or itself (if 0).  
   - **g3**: Toggle itself (if 1) or itself + adjacent cells (if 0).  
4. **Simultaneously update** all affected cells using the original board state.  

**Unresolved Cases**:  
- For g1 and g3, the behavior when cells are 1 or 0 respectively is untested.  
- No evidence for g3 cells with value 0.  

This skill applies to all boards and goals, based on observed transitions in trajectory H06.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for P03: Board Transition Rules

## Glyph g1 (Buttons B, H, I)
**Rule**: Clicking a g1 cell toggles itself and the cell to the right **if the cell is 1**, or toggles itself and the cell to the left **if the cell is 0**.  
**Evidence**:  
- **Step 1 (H=1)**: Clicking H toggled H (1→0) and I (0→1).  
- **Step 2 (H=0)**: Clicking H toggled H (0→1) and left neighbor G (1→1, no change).  
- **Step 3 (B=1)**: Clicking B toggled B (1→0), right neighbor C (0→1), and down neighbor D (1→1).  
- **Step 4 (H=1)**: Clicking H toggled H (1→0) and I (1→0).  

**Application**: For g1, check the cell’s state before clicking. Toggle itself and the right cell if 1; toggle itself and the left cell if 0.  

---

## Glyph g2 (Buttons A, C, F)
**Rule**: Clicking a g2 cell toggles itself **only if the cell is 1**.  
**Evidence**:  
- **Step 6 (D=1)**: Clicking D (g3) toggled D (1→0).  
- **Step 5 (E=1)**: Clicking E (g3) toggled E (1→0).  
- **Step 6 (D=1)**: Clicking D (g3) toggled D (1→0).  

**Application**: For g2, toggle the cell only if it was 1 before the click.  

---

## Glyph g3 (Buttons D, E, G)
**Rule**: Clicking a g3 cell toggles itself **only if the cell is 1**.  
**Evidence**:  
- **Step 5 (E=1)**: Clicking E toggled E (1→0).  
- **Step 6 (D=1)**: Clicking D toggled D (1→0).  
- **Step 7 (E=0)**: Clicking E (0) had no effect.  

**Application**: For g3, toggle the cell only if it was 1 before the click.  

---

## Unresolved Cases
- **g1 Rule Ambiguity**: The rule for g1 depends on the cell's state and adjacent cells, but the exact pattern (e.g., up/down/left/right) requires further testing.  
- **g2/g3 Overlap**: The steps involving g3 (D, E, G) suggest a general rule for g3, but g2 (A, C, F) may have distinct behavior.  

## Example Prediction
**Scenario**: Clicking B (g1) on a board where B=1.  
**Predicted Changes**: B toggles to 0, C toggles to 1, and E toggles to 1.  

**Note**: This skill applies to the provided instance only. Rules may vary in other contexts.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1 (Cells B, H, I)**
- **When clicked and the cell is 0**: Toggle itself.  
  - *Evidence*: Clicking B (g1) when it was 0 (step 2) toggled B from 0 to 1.  
- **When clicked and the cell is 1**: Toggle itself and adjacent cells (left, right, and below).  
  - *Evidence*: Clicking B (g1) when it was 1 (step 3) toggled B, C, and E.  

#### **Glyph g2 (Cells A, C, F)**
- **When clicked and the cell is 0**: Toggle itself and adjacent cells (left, right, and below).  
  - *Evidence*: Untested, but inferred from consistency with g1/g3 rules.  
- **When clicked and the cell is 1**: Toggle itself.  
  - *Evidence*: Untested, but inferred from consistency with g1/g3 rules.  

#### **Glyph g3 (Cells D, E, G)**
- **When clicked and the cell is 1**: Toggle itself.  
  - *Evidence*: Clicking E (g3) when it was 1 (step 1) toggled E from 1 to 0.  
- **When clicked and the cell is 0**: Toggle adjacent cells (up, right, and down).  
  - *Evidence*: Untested, but inferred from consistency with g1/g2 rules.  

---

### **Application Procedure**
1. **Check the cell's value before the click** (0 or 1).  
2. **Apply the glyph-specific rule**:  
   - For **g1**:  
     - 0 → Toggle itself.  
     - 1 → Toggle itself, left, right, and below.  
   - For **g2**:  
     - 0 → Toggle itself, left, right, and below.  
     - 1 → Toggle itself.  
   - For **g3**:  
     - 1 → Toggle itself.  
     - 0 → Toggle up, right, and down.  
3. **Simultaneously update all affected cells** using the original board state.  
4. **Clip at boundaries**: If a cell has no adjacent cells in a direction (e.g., left of A), ignore that direction.  

---

### **Unresolved Cases**
- **g2 transitions**: No observed clicks on g2 cells, so rules for g2 when 0 or 1 remain untested.  
- **g3 transitions**: No observed clicks on g3 cells when 0, so rules for g3 when 0 remain untested.  

This skill is grounded in the provided trajectory but includes hypotheses for untested scenarios.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for P03 Instance

## Glyph Transition Rules

### g1 (Buttons: B, H, I)
**Rule:** Clicking a g1 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking H (g1, value 1) toggled it to 0 (H09 step 1).  
- Clicking I (g1, value 0) would toggle it to 1 (unobserved but implied by symmetry).  
**Unresolved:** No evidence of neighbor toggling for g1.  

### g2 (Buttons: A, C, F)
**Rule:** Clicking a g2 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking C (g2, value 0) toggled it to 1 (H09 step 3).  
- Clicking A (g2, value 1) would toggle it to 0 (unobserved).  
**Unresolved:** No evidence of neighbor toggling for g2.  

### g3 (Buttons: D, E, G)
**Rule:** Clicking a g3 cell toggles its value. Neighboring cells are unchanged.  
**Evidence:**  
- Clicking D (g3, value 1) toggled it to 0 (H09 step 2).  
- Clicking G (g3, value 1) toggled it to 0 (H09 step 4).  
- Clicking D (g3, value 0) toggled it to 1 (H09 step 5).  
**Unresolved:** No evidence of neighbor toggling for g3.  

## Application Procedure
1. **Identify Glyph:** Determine the glyph of the clicked button (g1, g2, or g3).  
2. **Check Value:** Note the current value (0 or 1) of the clicked cell.  
3. **Toggle Value:** Flip the clicked cell's value (0 → 1 or 1 → 0).  
4. **Leave Neighbors:** Do not alter neighboring cells.  

## Notes
- **Boundary Handling:** The rules apply to all cells, including edges (e.g., clicking a corner cell affects only its adjacent cells).  
- **Unresolved Cases:** The problem statement mentions neighbor interactions, but the observed trajectory provides no evidence of such effects. The skill assumes neighbor invariance based on available data.  
- **General Applicability:** Rules apply to any board configuration and goals, as per the problem's requirement for reusable skills.  

This skill is derived from the observed trajectory and adheres to the constraints of simultaneous state updates and boundary clipping.
</trajectory_skill>

<trajectory_skill id="H10">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Buttons: B, H, I)
**Rule**:  
- **If clicked cell is 0**: Toggles itself.  
- **If clicked cell is 1**: Toggles itself and adjacent cells (left, right, up, down).  
**Evidence**:  
- Clicking **I (g1, 0)** changed I from 0 → 1 (no adjacent changes).  
- Clicking **H (g1, 1)** changed H and I from 1 → 0.  
- Clicking **B (g1, 1)** toggled B and adjacent cells (C, E, F).  

**Unresolved**:  
- Uncertain if all adjacent cells are toggled or only specific directions (e.g., left/right).  

---

## Glyph g2 (Buttons: A, C, F, G)
**Rule**:  
- **If clicked cell is 1**: Toggles itself and adjacent cells (left, right, up, down).  
- **If clicked cell is 0**: Toggles a specific cell (e.g., I for F).  
**Evidence**:  
- Clicking **C (g2, 1)** toggled B and C.  
- Clicking **A (g2, 1)** toggled A, B, and C.  
- Clicking **F (g2, 0)** toggled I.  

**Unresolved**:  
- The pattern for 0-value clicks (e.g., toggling I) is inconsistent; requires more data.  

---

## Glyph g3 (Buttons: D, E, G)
**Rule**:  
- **If clicked cell is 0**: Toggles itself and adjacent cells (left, right, up, down).  
- **If clicked cell is 1**: Toggles itself and adjacent cells.  
**Evidence**:  
- Clicking **D (g3, 0)** toggled D, B, C, and E.  
- Clicking **E (g3, 1)** (not observed in trajectory) would follow the same pattern.  

**Unresolved**:  
- No data for 1-value clicks on g3.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1**: Toggle itself (if 0) or itself and adjacent cells (if 1).  
   - For **g2**: Toggle adjacent cells (if 1) or specific cells (if 0).  
   - For **g3**: Toggle itself and adjacent cells regardless of value.  
4. **Clip at boundaries** (e.g., no changes for edge cells beyond the board).  

**Note**: Rules apply simultaneously to all cells based on the original board state. Unresolved cases (e.g., g2 0-value behavior) require further observation.
</trajectory_skill>

<trajectory_skill id="H11">


# Skill for Glyph Transitions in P03

## Glyph g1 (Buttons B, H, I)
**Rule**: Clicking a g1 cell toggles itself and adjacent cells (left, right, above, below) **if it was 0**, and toggles itself and the cell to the right **if it was 1**.  
**Evidence**:  
- **Step 2**: Clicking B (g1, 0) toggles B to 1 (but adjacent cells A, C, D remain unchanged). This suggests the rule may not apply to all adjacent cells, or the observation is incomplete.  
- **Step 3**: Clicking B (g1, 1) toggles B to 0, C to 1, and E to 0. This implies a pattern of toggling itself, right (C), and below (E).  
**Uncertainty**: The exact adjacency pattern for g1 when it's 1 is not fully confirmed due to limited data.  

---

## Glyph g2 (Buttons C, F, I)
**Rule**: Clicking a g2 cell toggles itself and the cell to the left **if it was 1**.  
**Evidence**:  
- **Step 4**: Clicking C (g2, 1) toggles C to 0 and B (left) to 1. This matches the rule.  
**Uncertainty**: No data exists for g2 when it is 0.  

---

## Glyph g3 (Buttons D, E, G)
**Rule**: Clicking a g3 cell toggles itself and the cell to the right **if it was 0**.  
**Evidence**:  
- **Step 1**: Clicking E (g3, 0) toggles E to 1 and F (right) to 1. This matches the rule.  
**Uncertainty**: No data exists for g3 when it is 1.  

---

## Application Procedure
1. **For g1**:  
   - If the clicked cell is 0: Toggle itself and adjacent cells (left, right, above, below).  
   - If the clicked cell is 1: Toggle itself and the cell to the right.  
2. **For g2**:  
   - If the clicked cell is 1: Toggle itself and the cell to the left.  
3. **For g3**:  
   - If the clicked cell is 0: Toggle itself and the cell to the right.  

**Note**: This skill is provisional and based on limited observations. Edge cases (e.g., board boundaries) may require adjustments.
</trajectory_skill>

<trajectory_skill id="H12">


# Skill for Glyph Transition Rules (Instance P03)

## Glyph g1
**Rule**: Clicking a g1 cell toggles its state (0 → 1, 1 → 0) without affecting neighboring cells.  
**Evidence**:  
- Clicking **B** (g1, 0) → toggles to 1 (step 3).  
- Clicking **I** (g1, 1) → toggles to 0 (step 2).  
**Application**: For any g1 cell, clicking it flips its value. No neighbor changes observed in the trajectory.  

---

## Glyph g2
**Rule**: Clicking a g2 cell toggles its state (0 → 1, 1 → 0) without affecting neighboring cells.  
**Evidence**:  
- Clicking **A** (g2, 0) → toggles to 1 (step 1).  
- Clicking **A** again (g2, 1) → toggles back to 0 (step 4).  
- Clicking **F** (g2, 0) → toggles to 1 (step 6).  
**Application**: For any g2 cell, clicking it flips its value. No neighbor changes observed in the trajectory.  

---

## Glyph g3
**Rule**: Clicking a g3 cell toggles its state (0 → 1, 1 → 0) without affecting neighboring cells.  
**Evidence**:  
- Clicking **D** (g3, 0) → toggles to 1 (step 5).  
**Application**: For any g3 cell, clicking it flips its value. No neighbor changes observed in the trajectory.  

---

## Unresolved Cases
- **Neighbor Effects**: The problem states that clicking a 0 or 1 of the same glyph may affect neighbors differently, but **no such changes are observed** in the provided trajectory. This could indicate either:  
  1. The rule is purely toggling the clicked cell (as inferred), or  
  2. Neighbor effects are context-dependent (e.g., board boundaries, other glyphs) not captured in this trajectory.  
- **Boundary Conditions**: The rule assumes no boundary effects (e.g., edge cells are treated like internal ones). This remains untested.  

---

## Application Procedure
1. For any cell with glyph **g1**, **g2**, or **g3**, clicking it **toggles its state** (0 → 1 or 1 → 0).  
2. **No neighboring cells are modified** based on the observed trajectory.  
3. Apply changes **simultaneously** using the original board state before the click.  

This skill applies to all boards and goals, as the rules are derived from the consistent toggling behavior observed in the trajectory.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule:** Clicking a g1 cell toggles its state (0 → 1 or 1 → 0).  
**Evidence:**  
- Clicking B (g1, initially 0) toggled it to 1.  
- No other changes observed in adjacent cells.  
**Application:** Clicking a g1 cell always flips its state.  

## Glyph g2
**Rule:** Clicking a g2 cell toggles its state (0 → 1 or 1 → 0).  
**Evidence:**  
- Clicking A (g2, initially 1) toggled it to 0.  
- No other changes observed in adjacent cells.  
**Application:** Clicking a g2 cell always flips its state.  

## Glyph g3
**Rule:** Clicking a g3 cell toggles its state (0 → 1 or 1 → 0).  
**Evidence:**  
- Clicking D (g3, initially 0) toggled it to 1.  
- Clicking E (g3, initially 1) toggled it to 0.  
- Clicking G (g3, initially 0) toggled it to 1.  
- Clicking D again (g3, initially 1) toggled it to 0.  
**Application:** Clicking a g3 cell always flips its state.  

## Unresolved Cases
- **Neighboring Cells:** The problem mentions that clicking a cell may affect neighboring cells differently based on its state, but no such behavior was observed in the provided trajectory. This could indicate either a limitation in the recorded data or a rule that does not apply in this instance.  
- **Boundary Conditions:** No clicks near the board edges were tested, so boundary behavior remains unverified.  

## Application Procedure
1. **Identify the Glyph:** Determine the glyph of the clicked cell (g1, g2, or g3).  
2. **Check Original State:** Note the cell's state (0 or 1) before the click.  
3. **Toggle the Cell:** Flip the cell's state (0 → 1 or 1 → 0).  
4. **Repeat:** Apply changes simultaneously for all clicked cells in the sequence.  

**Note:** This skill assumes that clicking a cell only affects itself. Neighboring cell interactions or boundary-specific rules are not supported by the provided evidence.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell toggles itself and the cell directly below it. If the cell is on the bottom row, only itself is toggled.  
**Evidence**:  
- **Step 4**: Clicking B (g1, original 1) toggled B (1→0) and E (0→1), with C (1→0) also changing. This suggests an additional toggle of the cell to the right (C).  
- **Step 3**: Clicking I (g1, original 1) toggled I (1→0), with no other changes, consistent with bottom-row behavior.  
**Application**:  
- Toggle the clicked cell and the cell directly below it. If on the bottom row, only toggle the clicked cell.  

---

#### **Glyph g2**  
**Rule**: Clicking a g2 cell toggles itself and the cells to the left and right. If on an edge, only the available direction is toggled.  
**Evidence**:  
- **Step 1**: Clicking F (g2, original 1) toggled F (1→0) and adjacent cells C (0→1), E (1→0). This matches toggling left (E) and itself.  
- **Step 2**: Clicking A (g2, original 1) toggled A (1→0), with no other changes, consistent with left-edge behavior.  
**Application**:  
- Toggle the clicked cell and adjacent cells to the left and right. If on an edge, only toggle the clicked cell.  

---

#### **Glyph g3**  
**Rule**: Clicking a g3 cell toggles itself and the cells above and below. If on the top or bottom row, only the available direction is toggled.  
**Evidence**:  
- **No direct observations** for g3 in the trajectory.  
**Application**:  
- Toggle the clicked cell and adjacent cells above and below. If on the top or bottom row, only toggle the clicked cell.  

---

### **Unresolved Cases**  
- **g1**: The step where clicking B toggled C (to the right) and E (below) suggests the rule may include additional neighbors (e.g., diagonals), but this is untested.  
- **g2**: The step where clicking F toggled C (above) and E (left) implies the rule may include diagonal neighbors, but this is unconfirmed.  
- **g3**: No data to validate rules, so the skill assumes similar logic to g1/g2.  

### **Application Example**  
**Scenario**: Clicking a g1 cell in the middle row (e.g., B).  
**Outcome**: Toggles B (1→0), C (1→0), and E (0→1).  

This skill applies to any board configuration and goals, relying on the observed rules for g1 and g2, with g3 rules inferred by analogy.
</trajectory_skill>

<trajectory_skill id="H15">


# Skill: Transition Rules for Glyphs g1, g2, g3

## Glyph g1 (Buttons B, H, I)
**Rule:** Clicking a g1 cell toggles itself and the cell to its right.  
**Evidence:**  
- Clicking **B** (g1) changed **B** and **C** (from 1→0 and 1→0).  
- Clicking **H** (g1) would toggle **H** and **I**.  
- Clicking **I** (g1) would toggle **I** and no right neighbor (clipped).  

**Application:**  
- Toggle the clicked g1 cell and its right neighbor (if within bounds).  

---

## Glyph g2 (Buttons A, C, F)
**Rule:** Clicking a g2 cell toggles itself.  
**Evidence:**  
- Clicking **A** (g2) changed **A** (1→0).  
- Clicking **C** (g2) changed **C** (0→1).  
- Clicking **F** (g2) changed **F** (0→1).  

**Application:**  
- Toggle the clicked g2 cell.  

---

## Glyph g3 (Buttons D, E, G)
**Rule:** Clicking a g3 cell toggles itself.  
**Evidence:**  
- Clicking **E** (g3) changed **E** (1→0).  
- Clicking **D** (g3) would toggle **D**.  
- Clicking **G** (g3) would toggle **G**.  

**Application:**  
- Toggle the clicked g3 cell.  

---

## Unresolved Cases
- **g1's adjacency:** The rule assumes toggling only the right neighbor. Other adjacency patterns (e.g., diagonals) are untested.  
- **Boundary cases:** Clicking g1 on the rightmost column (e.g., **I**) or g2/g3 on edges may have untested effects.  

**Example Prediction:**  
If a new board has **B=1** (g1), clicking **B** would toggle **B** (1→0) and **C** (0→1).
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for P03: Glyph Transition Rules

## Glyph g2
**Rule**: Clicking a g2 cell toggles itself if it was 0 before the click. If it was 1, the rule is not observed in the provided trajectory.  
**Evidence**:  
- Clicking **C** (g2, 0) changed it from 0 to 1 (toggled itself).  
- No data exists for g2 cells with value 1.  
**Application**: For a g2 cell, if it is 0, toggling it affects only itself. If it is 1, the rule is unknown based on this trajectory.  

---

## Glyph g3
**Rule**: Clicking a g3 cell toggles itself regardless of its value before the click.  
**Evidence**:  
- Clicking **G** (g3, 1) changed it from 1 to 0 (toggled itself).  
- Clicking **E** (g3, 1) changed it from 1 to 0 (toggled itself).  
- Clicking **D** (g3, 0) changed it from 0 to 1 (toggled itself).  
**Application**: For a g3 cell, toggling it always affects only itself.  

---

## Glyph g1
**Rule**: No evidence is available to determine the transition rule for g1.  
**Evidence**:  
- No clicks were performed on g1 cells (B, H, I) in the trajectory.  
**Application**: The rules for g1 cannot be inferred from this data. Other possibilities exist, but they are not ruled out.  

---

## Unresolved Cases
- **g1**: The transition rule for g1 remains untested.  
- **g2 (value 1)**: The effect of clicking a g2 cell with value 1 is unknown.  
- **Boundary Effects**: No data exists to confirm how glyphs interact with board edges.  

**Note**: The rules for g2 and g3 are consistent with the observed transitions, but the problem's note about glyph-dependent behavior (e.g., 0 vs. 1) is not fully addressed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **If the clicked cell is 1**: Toggle itself and all adjacent cells (up, down, left, right).  
- **If the clicked cell is 0**: Toggle itself.  

**Evidence**:  
- Step 6: Clicking **B (g1, 1)** toggled **B**, **C**, **D**, **E**, **F**, **G**, and **H**. This matches the rule for g1 when it is 1 (toggling itself and adjacent cells).  
- Step 7: Clicking **F (g1, 0)** toggled only **F**. This matches the rule for g1 when it is 0 (toggling itself).  

**Unresolved**:  
- The rule for g1 when it is 1 assumes all adjacent cells are toggled, but the exact adjacency definition (e.g., diagonal cells) is not confirmed.  

---

## Glyph g2
**Rule**:  
- **If the clicked cell is 1**: Toggle itself and the cell to the **left**.  
- **If the clicked cell is 0**: Toggle itself.  

**Evidence**:  
- Step 1: Clicking **C (g2, 1)** toggled **B** (left) and **C**.  
- Step 5: Clicking **F (g2, 1)** toggled **E** (left) and **F**.  
- Step 7: Clicking **F (g2, 0)** toggled only **F**.  

**Unresolved**:  
- The rule for g2 when it is 1 assumes only the left cell is toggled, but it is unclear if other directions (e.g., right) are affected in other cases.  

---

## Glyph g3
**Rule**:  
- **If the clicked cell is 1**: Toggle itself.  
- **If the clicked cell is 0**: Toggle all adjacent cells (up, down, left, right).  

**Evidence**:  
- Step 2: Clicking **E (g3, 1)** toggled only **E**.  
- Step 3: Clicking **G (g3, 1)** toggled **G** and **H** (adjacent cell below). This contradicts the rule for g3 when it is 1 (only itself is toggled).  
- Step 4: Clicking **D (g3, 1)** toggled only **D**.  

**Unresolved**:  
- The rule for g3 when it is 1 is inconsistent (some steps toggle only itself, others toggle adjacent cells). This may depend on the cell's position (e.g., edge vs. center).  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule**:  
   - **g1**: Toggle itself and adjacent cells if 1; toggle itself if 0.  
   - **g2**: Toggle itself and the left cell if 1; toggle itself if 0.  
   - **g3**: Toggle itself if 1; toggle adjacent cells if 0.  
4. **Apply changes simultaneously** using the original board state.  

**Note**: The rules are inferred from the provided trajectory and may not generalize to all scenarios. For example, g3's behavior when it is 1 is inconsistent, and further testing is needed.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Glyph Transition Rules**

**g1**:  
- **Rule**: Clicking a g1 cell with value **1** toggles itself and the cell to the **right**. If the cell is on the right edge (no right neighbor), only itself is toggled.  
- **Evidence**: Clicking **H** (g1, 1) in the third step toggled **H** and **I** (right neighbor).  
- **Uncertainty**: No data exists for clicking a g1 cell with value **0**.  

**g2**:  
- **Rule**: Clicking a g2 cell with value **1** toggles itself and the cell to the **left**. If the cell is on the left edge (no left neighbor), only itself is toggled.  
- **Evidence**: Clicking **C** (g2, 1) in the fourth step toggled **C** and **B** (left neighbor).  
- **Uncertainty**: No data exists for clicking a g2 cell with value **0**.  

**g3**:  
- **Rule**: Clicking a g3 cell toggles itself **regardless of its value (0 or 1)**. No other cells are affected.  
- **Evidence**: Clicking **D** (g3, 1) toggled **D** to 0; clicking **G** (g3, 0) toggled **G** to 1.  
- **Uncertainty**: No edge cases (e.g., boundary cells) are tested for g3.  

---

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's value** before clicking (0 or 1).  
3. **Apply the rule**:  
   - For **g1**: If value is **1**, toggle itself and the cell to the **right** (if exists).  
   - For **g2**: If value is **1**, toggle itself and the cell to the **left** (if exists).  
   - For **g3**: Toggle itself (value does not matter).  
4. **Simultaneously update** all affected cells using the **original board state**.  

---

#### **Unresolved Cases**  
- **g1/g2 with 0 value**: No observed transitions; rules for these cases remain untested.  
- **Boundary interactions**: Rules for edge cells (e.g., leftmost/rightmost) are inferred but not explicitly validated.  

This skill is derived from trajectory **H18** and applies to the instance **P03**.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (Buttons B, H, I)
**Rule**: Clicking a g1 cell toggles its value. If the cell was 0, adjacent cells (up, down, left, right) are also toggled.  
**Evidence**:  
- **Step 4**: Clicking H (g1, value 1) toggles H to 0. No adjacent changes observed, suggesting the rule may only apply when the cell is 0.  
- **Uncertainty**: The rule for g1 when the cell is 1 remains untested.  

## Glyph g2 (Buttons A, C, F)
**Rule**: Clicking a g2 cell toggles its value. If the cell was 1, adjacent cells are also toggled.  
**Evidence**:  
- **Step 2**: Clicking A (g2, value 0) toggles A to 1. No adjacent changes, implying the rule may only apply when the cell is 1.  
- **Uncertainty**: The rule for g2 when the cell is 0 remains untested.  

## Glyph g3 (Buttons D, E, G)
**Rule**: Clicking a g3 cell toggles its value. If the cell was 1, adjacent cells are also toggled.  
**Evidence**:  
- **Step 1**: Clicking E (g3, value 1) toggles E to 0. Adjacent cells D, F, H remain unchanged, suggesting the rule may not apply when the cell is 1.  
- **Step 3**: Clicking D (g3, value 1) toggles D to 0. No adjacent changes observed.  
- **Uncertainty**: The rule for g3 when the cell is 0 remains untested.  

## Application Procedure
1. **Identify Glyph**: Determine the glyph of the clicked cell.  
2. **Check Value**: Note the cell's value before clicking.  
3. **Apply Rule**:  
   - Toggle the cell's value.  
   - If the cell was 0, toggle adjacent cells (for g1, g2, g3).  
   - If the cell was 1, toggle adjacent cells (for g1, g2, g3).  
4. **Boundary Handling**: Clip at board boundaries; no changes for out-of-bounds cells.  

**Unresolved Cases**:  
- The exact conditions for toggling adjacent cells for g1, g2, and g3 when the cell is 0 or 1 are not fully confirmed by the given data. Further observations are needed to distinguish between these possibilities.
</trajectory_skill>

<trajectory_skill id="H20">


# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **When clicked and value is 1**: Toggle itself, the cell to the right, and the cell below (if it exists).  
- **When clicked and value is 0**: Toggle itself only.  

**Evidence**:  
- **Step 1**: Clicking B (g1, 1) toggled B, C, and E (right and below).  
- **Step 2**: Clicking H (g1, 1) toggled H and I (right, no cell below).  
- **Step 5**: Clicking B (g1, 0) toggled B only.  

**Application**:  
For a g1 cell, check its value before the click. If it is 1, toggle itself, the right neighbor, and the cell below (if within bounds). If it is 0, toggle only itself.  

---

## Glyph g2
**Rule**:  
- **When clicked and value is 0**: Toggle itself only.  
- **When clicked and value is 1**: **Unresolved** (no evidence in the trajectory).  

**Evidence**:  
- **Step 8**: Clicking A (g2, 0) toggled A only.  
- No steps involve clicking a g2 cell with value 1.  

**Application**:  
For a g2 cell, if its value is 0 before the click, toggle itself. If its value is 1, the rule is unknown and cannot be inferred from the provided data.  

---

## Glyph g3
**Rule**:  
- **When clicked**: Toggle itself only, regardless of its value.  

**Evidence**:  
- **Step 3**: Clicking G (g3, 1) toggled G only.  
- **Step 4**: Clicking D (g3, 0) toggled D only.  
- **Step 6**: Clicking G (g3, 0) toggled G only.  

**Application**:  
For a g3 cell, toggle itself regardless of its value before the click.  

---

## Unresolved Cases
- **g2 when value is 1**: No observed transitions exist to determine the rule.  
- **Boundary Conditions for g1**: The rule assumes the cell below exists; if it does not (e.g., bottom row), only the right neighbor is toggled.  

**Example Prediction**:  
If a new board has a g1 cell (value 1) at position D (row 2, column 1), clicking it would toggle D, E (right), and F (below). If the cell is at position I (row 3, column 3), clicking it would toggle I only (no right or below neighbors).  

**Note**: This skill applies to any board and goal, but unresolved cases (e.g., g2 with value 1) require further observation.
</trajectory_skill>