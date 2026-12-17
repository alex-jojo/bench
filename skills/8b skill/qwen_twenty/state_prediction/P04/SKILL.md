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

<trajectory_skill id="H02">


# Skill for Instance P04

## Glyph g1 (Buttons D, G, I)
### Rule
Clicking a g1 cell flips the clicked cell.  
### Supporting Evidence
- **Step 2 (Click D)**: Original value of D was 1 → flipped to 0.  
- **Step 4 (Click G)**: Original value of G was 1 → flipped to 0.  
### Application Procedure
When clicking a g1 cell, invert its value (0→1 or 1→0). No other cells are affected.

---

## Glyph g2 (Buttons B, H, F)
### Rule
Clicking a g2 cell flips the clicked cell and its right neighbor.  
### Supporting Evidence
- **Step 1 (Click H)**: H (0) flipped to 1; right neighbor I (1) flipped to 0.  
- **Step 3 (Click B)**: B (0) flipped to 1; right neighbor C (0) flipped to 1.  
### Application Procedure
When clicking a g2 cell, flip the clicked cell and the cell to its right. If the right neighbor is out of bounds, it remains unchanged.

---

## Glyph g3 (Buttons A, C, E)
### Rule
**Unresolved**  
No recorded attempts involve g3 cells, so their transition rules cannot be determined from the provided data.  
### Supporting Evidence
- No clicks on g3 cells in the trajectory.  
### Application Procedure
Rules for g3 are unknown. Further experimentation is required to infer their behavior.  

---

## Unresolved Cases
- **g3 Rules**: The absence of data involving g3 cells means their transition rules remain undetermined.  
- **Boundary Effects**: The rules for g1 and g2 assume that out-of-bounds neighbors are ignored (e.g., clicking a corner cell affects only adjacent cells). This aligns with the problem's boundary clipping rule.  

This skill applies to the recorded trajectory and generalizes to other boards with the same glyph rules.
</trajectory_skill>

<trajectory_skill id="H03">


# Skill for Transition Rules of Glyphs g1, g2, g3

## Glyph g1 (e.g., D, G, I)
**Rule**: Clicking a g1 cell flips its value. Neighbors are unaffected.  
**Evidence**:  
- Clicking D (g1, original 0) in step 4 flips D to 1, with no neighbor changes.  
- Clicking G (g1, original 0) in step 7 flips G to 1, with no neighbor changes.  
- Clicking I (g1, original 0) in step 6 flips I to 1, with no neighbor changes.  
**Applicability**: Always flips the clicked cell. No neighbor interaction.  

---

## Glyph g2 (e.g., B, F, H)
**Rule**:  
- **If clicked on 1**: Flip the clicked cell and its right neighbor.  
- **If clicked on 0**: Flip only the clicked cell.  
**Evidence**:  
- Clicking B (g2, original 1) in step 2 flips B to 0 and right neighbor C to 1.  
- Clicking F (g2, original 0) in step 3 flips F to 1, with no neighbor changes.  
- Clicking H (g2, original 0) would flip H only if clicked.  
**Applicability**: Depends on clicked value. Right neighbor is flipped only when clicked value is 1.  

---

## Glyph g3 (e.g., A, C, E)
**Rule**:  
- **If clicked on 1**: Flip the clicked cell and its left neighbor.  
- **If clicked on 0**: Flip the clicked cell, left, and right neighbors.  
**Evidence**:  
- Clicking E (g3, original 1) in step 1 flips E to 0 and left neighbor D to 0.  
- Clicking E (g3, original 0) in step 5 flips E to 1, left neighbor D to 0, and right neighbor F to 1.  
- Clicking C (g3, original 0) would flip C, left neighbor B, and right neighbor D (if exists).  
**Applicability**: Depends on clicked value. Left and/or right neighbors are flipped based on the rule.  

---

## Application Procedure
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule**:  
   - For **g1**: Flip the clicked cell.  
   - For **g2**:  
     - If clicked value is 1: Flip clicked cell and right neighbor.  
     - If clicked value is 0: Flip only clicked cell.  
   - For **g3**:  
     - If clicked value is 1: Flip clicked cell and left neighbor.  
     - If clicked value is 0: Flip clicked cell, left, and right neighbors.  
4. **Clip at boundaries**: If a neighbor does not exist (e.g., edge cells), ignore it.  

## Unresolved Cases
- **Edge cases**: For cells on the edge (e.g., C, G, I), the rule still applies but may affect fewer neighbors (e.g., C has no right neighbor).  
- **Untested scenarios**: Rules for g2/g3 when clicked on 1 but with no left/right neighbor.  

This skill is derived from the observed transitions in the trajectory and applies to any board configuration.
</trajectory_skill>

<trajectory_skill id="H04">


# Skill for Instance P04

## Glyph Transition Rules

### **g1 Rule**
- **Action:** Clicking a g1 cell **flips** itself.
- **Evidence:** 
  - Clicking **G** (g1, original value 0) changes it to 1.
  - Clicking **D** (g1, original value 1) changes it to 0.
  - Clicking **I** (g1, original value 1) changes it to 0.
- **Application:** When a g1 cell is clicked, its value is toggled (0 → 1, 1 → 0). No neighbors are affected.

### **g2 Rule**
- **Action:** Clicking a g2 cell **flips itself** and the **right neighbor** (if it exists).
- **Evidence:**
  - Clicking **B** (g2, original value 1) flips itself to 0 and the right neighbor **C** (g3) from 0 to 1.
  - Clicking **F** (g2, original value 0) flips itself to 1 (no right neighbor, so only itself changes).
- **Application:** When a g2 cell is clicked, it toggles itself. If there is a right neighbor, it also toggles that neighbor. The left and other neighbors are unaffected.

### **g3 Rule**
- **Uncertain:** No steps in the trajectory involve clicking a g3 cell, so its transition rule cannot be determined from the given data.
- **Possibility:** If a g3 cell is clicked, it might follow a rule similar to g1 or g2, but this is untested. For example, it could flip itself or interact with neighbors, but there is no evidence to confirm this.

---

## Application Procedure
1. **For g1 cells:** Clicking toggles the cell itself. Example: Clicking **D** (g1) changes it from 1 to 0.
2. **For g2 cells:** Clicking toggles the cell and its right neighbor (if exists). Example: Clicking **B** (g2) toggles **B** and **C**.
3. **For g3 cells:** Rule is **unconfirmed**. If a g3 cell is clicked, its behavior depends on unobserved rules. No application is possible without additional data.

---

## Notes
- **g1** and **g2** rules are fully supported by the trajectory.
- **g3** rule remains unresolved due to lack of direct observations. Future experiments with g3 clicks are needed to confirm its behavior.
</trajectory_skill>

<trajectory_skill id="H05">


# Skill: Toggle Button State

## Glyph-Specific Rules

### **g1**
- **Rule**: Clicking a g1 button flips its own state (0 → 1, 1 → 0). No neighbors are affected.
- **Evidence**: Clicking D (g1) when it was 0 flipped it to 1 (Step 4). Clicking G (g1) when it was 1 did not change it (initial state). No neighbor changes observed.
- **Application**: Toggle the clicked g1 cell; leave all neighbors unchanged.

### **g2**
- **Rule**: Clicking a g2 button flips its own state (0 → 1, 1 → 0). No neighbors are affected.
- **Evidence**: Clicking F (g2) when it was 0 flipped it to 1 (Step 1). Clicking B (g2) when it was 1 flipped it to 0 (Step 2). Clicking F again when it was 1 flipped it to 0 (Step 3). No neighbor changes observed.
- **Application**: Toggle the clicked g2 cell; leave all neighbors unchanged.

### **g3**
- **Rule**: Clicking a g3 button flips its own state (0 → 1, 1 → 0). No neighbors are affected.
- **Evidence**: Clicking C (g3) when it was 0 flipped it to 1 (Step 6). No neighbor changes observed.
- **Application**: Toggle the clicked g3 cell; leave all neighbors unchanged.

## General Applicability
- **Boundary Conditions**: All rules apply regardless of board boundaries (no edge effects observed).
- **Unresolved Cases**: No evidence of neighbor-dependent rules. All observed changes are confined to the clicked cell. The rules are consistent across all glyphs and states.

## Application Procedure
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).
2. **Check the current state** of the clicked cell (0 or 1).
3. **Flip the clicked cell** (0 → 1, 1 → 0).
4. **Leave all neighboring cells unchanged**.
5. **Repeat** for subsequent clicks, using the original board state for simultaneous updates.

This skill is valid for all boards and goals, as the rules are consistent across observations.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill for P04: Button Transition Rules

---

#### **Glyph g1 (Buttons: D, G, I)**  
**Rule**: Clicking a g1 cell toggles **itself**.  
**Evidence**:  
- **Step 1**: Clicking D (g1, value 1) changes D from 1 → 0.  
- **Step 4**: Clicking I (g1, value 1) changes I from 1 → 0.  
- **Step 5**: Clicking B (g2) does not affect g1 cells.  
**Applicability**: This rule applies universally for g1. No boundary effects are observed.  

---

#### **Glyph g2 (Buttons: B, F, H)**  
**Rule**: Clicking a g2 cell toggles **itself** and the **cell to the right** **if the clicked cell is 1**; toggles **only itself** if the clicked cell is 0.  
**Evidence**:  
- **Step 2**: Clicking F (g2, value 1) toggles F from 1 → 0 (no cell to the right, so only itself).  
- **Step 3**: Clicking H (g2, value 0) toggles H from 0 → 1 (only itself).  
- **Step 5**: Clicking B (g2, value 1) toggles B from 1 → 0 and C from 0 → 1 (cell to the right).  
**Applicability**: This rule applies to all g2 cells. Boundary cases (e.g., rightmost column) result in no additional toggles.  

---

#### **Glyph g3 (Buttons: A, C, E)**  
**Rule**: **Unresolved**.  
**Evidence**:  
- No steps in the trajectory involve clicking g3 cells (A, C, E).  
- The initial and final states show g3 cells as 0 or 1, but no transitions are observed.  
**Applicability**: Cannot infer a rule from the provided data. Further experiments are required to determine behavior.  

---

### **Application Procedure**  
1. **For g1**: Clicking toggles the clicked cell.  
2. **For g2**:  
   - If the clicked cell is **1**, toggle itself and the cell to the right.  
   - If the clicked cell is **0**, toggle only itself.  
3. **For g3**: No rule can be determined from the given data.  

### **Unresolved Cases**  
- **g3**: No observed transitions.  
- **Boundary Effects**: For g2, clicking the rightmost column (e.g., F) toggles only itself, as expected. No evidence of edge-specific rules.  

This skill is based on the provided trajectory and applies to the instance P04.
</trajectory_skill>

<trajectory_skill id="H07">


# Skill for P04: Transition Rules for Glyphs g1, g2, and g3

## **Glyph g1**
- **Rule**: Clicking a g1 cell flips its value (0 → 1, 1 → 0). No neighboring cells are affected.
- **Evidence**: 
  - Clicking D (g1, 0) → D becomes 1 (Step 1).
  - Clicking D (g1, 1) → D becomes 0 (Step 4).
  - Clicking I (g1, 0) → I becomes 1 (Step 7).
- **Applicability**: Always applies to g1 cells. Boundary cases (e.g., edge cells) only affect the clicked cell.

---

## **Glyph g2**
- **Rule**: Clicking a g2 cell flips its value and also flips the value of the cell to its right (if it exists). If the cell is on the rightmost column, only the clicked cell is flipped.
- **Evidence**:
  - Clicking H (g2, 1) → H becomes 0 and I (right neighbor) becomes 0 (Step 2).
  - Clicking F (g2, 0) → F becomes 1 (no right neighbor, Step 5).
  - Clicking F (g2, 1) → F becomes 0 (Step 8).
- **Applicability**: Applies to all g2 cells. Right neighbor is only affected if it exists.

---

## **Glyph g3**
- **Rule**: Clicking a g3 cell flips its value and also flips the value of the cell to its left (if it exists). If the cell is on the leftmost column, only the clicked cell is flipped.
- **Evidence**:
  - Clicking A (g3, 0) → A becomes 1 (no left neighbor, Step 3).
  - Clicking E (g3, 0) → E becomes 1 and D (left neighbor) becomes 1 (Step 6).
- **Applicability**: Applies to all g3 cells. Left neighbor is only affected if it exists.

---

## **Unresolved Cases**
- **Boundary Interactions**: While the rules handle edge cases (e.g., no neighbors), the problem does not provide explicit examples of interactions involving multiple boundaries (e.g., top-left corner). These cases are assumed to follow the same logic.
- **Overlapping Rules**: The rules for g2 and g3 involve neighboring cells, but no conflicts were observed in the trajectory. All transitions align with the inferred rules.

## **Application Procedure**
1. **Identify Glyph**: Determine the glyph of the clicked cell (g1, g2, or g3).
2. **Check Position**:
   - For **g1**: Flip the clicked cell.
   - For **g2**: Flip the clicked cell and its right neighbor (if exists).
   - For **g3**: Flip the clicked cell and its left neighbor (if exists).
3. **Boundary Handling**: Ignore non-existent neighbors (e.g., right neighbor for rightmost cells).

This skill is derived from the observed transitions in the trajectory and applies universally to all boards with the same glyph configurations.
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

<trajectory_skill id="H09">


# Skill for P04: Transition Rules for Glyphs g1, g2, g3

## Glyph g1
**Rule**:  
- **When clicked as 0**: Flips itself to 1. No effect on neighbors.  
- **When clicked as 1**: No change.  

**Evidence**:  
- Clicking **I (g1, 0)** in step 1 flips it to 1 (no neighbor changes).  
- Clicking **G (g1, 1)** in step 4 has no effect.  

**Application**:  
If a g1 cell is 0, clicking it toggles it to 1. If it is 1, clicking has no effect.  

---

## Glyph g2
**Rule**:  
- **When clicked as 1**: Flips itself to 0. No effect on neighbors.  
- **When clicked as 0**: No change.  

**Evidence**:  
- Clicking **F (g2, 1)** in step 2 flips it to 0 (no neighbor changes).  
- Clicking **B (g2, 0)** in step 5 has no effect.  

**Application**:  
If a g2 cell is 1, clicking it toggles it to 0. If it is 0, clicking has no effect.  

---

## Glyph g3
**Rule**:  
- **When clicked as 0**:  
  - Flips itself to 1.  
  - Flips its **left neighbor** to 1 (if it exists).  
- **When clicked as 1**: Flips itself to 0.  

**Evidence**:  
- Clicking **C (g3, 0)** in step 3 flips **B** and **C** (left neighbor and self).  
- Clicking **A (g3, 1)** in step 6 flips **A** to 0 (no neighbor changes).  

**Application**:  
If a g3 cell is 0, clicking it toggles itself and its left neighbor (if present). If it is 1, clicking toggles itself.  

---

## Unresolved Cases
- **Boundary conditions for g3**: Clicking a g3 cell on the leftmost column (e.g., A) when it is 0 would only flip itself (no left neighbor). This is inferred but not explicitly tested.  
- **Neighbor interactions**: The rules assume no complex neighbor dependencies, but the problem allows for compound stencils (e.g., down_right). Further observations are needed to confirm.  

## Application Procedure
1. **Identify the glyph** of the clicked cell (A–I).  
2. **Check its current value** (0 or 1).  
3. **Apply the rule**:  
   - For **g1**: Toggle to 1 if 0; no change if 1.  
   - For **g2**: Toggle to 0 if 1; no change if 0.  
   - For **g3**: Toggle self to 1 (or 0) and toggle left neighbor (if exists) if 0 (or 1).  
4. **Simultaneously update** all affected cells using the original board state.  

This skill is validated by the trajectory H09 and applies to all boards in the same instance.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Transition Rules of Glyphs g1, g2, and g3

---

#### **Glyph g1**  
**Rule**: Clicking a `g1` button toggles itself and the cell **two steps to the right and one step down** (if within bounds).  
**Evidence**:  
- **Step 2**: Clicking `I` (g1) toggles itself (from 1 → 0).  
- **Step 5**: Clicking `A` (g1) toggles `D` (row 2, column 2) and `E` (row 2, column 3).  
  - `A` (1,1) → two steps right and one down: (1+1, 1+2) = (2,3) → `E`, and one step down: (2,1) → `D`.  
  - This matches the observed toggles of `D` and `E`.  

**Unresolved**:  
- No evidence for other positions (e.g., clicking `G` or `H` with g1).  
- Rule assumes specific neighbor relationships not explicitly tested.

---

#### **Glyph g2**  
**Rule**: Clicking a `g2` button toggles **only itself**.  
**Evidence**:  
- **Step 1**: Clicking `H` (g2) toggles itself (1 → 0).  
- **Step 4**: Clicking `H` (g2) toggles itself back (0 → 1).  
- **Step 2**: Clicking `I` (g1) toggles itself (1 → 0), but this is unrelated to g2.  

**Unresolved**:  
- No evidence of interactions with neighbors for g2.  
- Rule assumes no dependency on neighbor states, which may not hold for all scenarios.

---

#### **Glyph g3**  
**Rule**: Clicking a `g3` button toggles **itself, its left neighbor, and the cell two steps down** (if within bounds).  
**Evidence**:  
- **Step 3**: Clicking `C` (g3) toggles `B` (left), `C` (itself), and `I` (two steps down).  
- **Step 6**: Clicking `E` (g3) toggles `D` (left), `E` (itself), and `G` (two steps down).  

**Unresolved**:  
- No evidence for other positions (e.g., clicking `F` or `G` with g3).  
- Rule assumes specific neighbor relationships not explicitly tested.

---

### **Application Procedure**  
1. **For g1**:  
   - Toggle the clicked cell and the cell **two steps right and one step down** (if within bounds).  
2. **For g2**:  
   - Toggle **only the clicked cell**.  
3. **For g3**:  
   - Toggle the clicked cell, its **left neighbor**, and the cell **two steps down** (if within bounds).  

**Note**: Rules apply independently of the board state and are applied simultaneously using the original board configuration. Boundary conditions (e.g., edges of the grid) are clipped, and no chained clicks are triggered.  

---

### **Unresolved Cases**  
- **g1**: Rule for clicking cells in the bottom row (e.g., `I`) or rightmost column (e.g., `C`) is untested.  
- **g2**: Interaction with neighbors (e.g., if the clicked cell is 0) is not observed.  
- **g3**: Behavior for cells in the bottom row (e.g., `G`, `H`, `I`) is untested.  

This skill is derived from the provided trajectory and assumes no additional rules beyond the observed patterns.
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

<trajectory_skill id="H12">


# Skill for P04: Button Transition Rules

## Glyph Rule Inference

### g1 (Buttons: D, G, I)
**Rule:** Clicking a g1 cell toggles its value.  
**Evidence:**  
- Clicking G (initial 0) → 1 (toggled)  
- Clicking I (initial 1) → 0 (toggled)  
- Clicking I (initial 0) → 1 (toggled)  
**Boundary Behavior:** No neighbor changes observed.  

### g2 (Buttons: B, F, H)
**Rule:** Clicking a g2 cell toggles its value.  
**Evidence:**  
- Clicking H (initial 0) → 1 (toggled)  
**Boundary Behavior:** No neighbor changes observed.  

### g3 (Buttons: A, C, E)
**Rule:** Clicking a g3 cell toggles itself and all cells in the same row and column.  
**Evidence:**  
- Clicking C (initial 1) → C toggles to 0, and adjacent cells B (row 1), D (column 1), F (row 1), G (column 1), I (row 3) toggle.  
  - Observed changes: B (0→1), G (0→1), I (0→1)  
  - D and F remained unchanged, suggesting partial rule application or boundary clipping.  

---

## Application Procedure

1. **For g1 (D, G, I):**  
   - Toggle the clicked cell's value.  
   - No neighbor changes.  

2. **For g2 (B, F, H):**  
   - Toggle the clicked cell's value.  
   - No neighbor changes.  

3. **For g3 (A, C, E):**  
   - Toggle the clicked cell's value.  
   - Toggle all cells in the same row and column (if within bounds).  

---

## Unresolved Cases

- **g3 Neighbor Scope:** The rule for g3 may involve additional neighbors or conditions not fully observed in the trajectory.  
- **Boundary Effects:** The observed changes for g3 suggest partial application of row/column toggles, but exact stencil is uncertain.  

This skill applies to the provided instance and may require adjustments for other boards.
</trajectory_skill>

<trajectory_skill id="H13">


# Skill for P04: Button Transition Rules

## Glyph g1 (Buttons: D, G, I)
- **Rule**: Clicking a g1 button flips itself.
- **Evidence**: 
  - Clicking G (initially 0) changed it to 1 (step 3).
  - Clicking I (initially 1) changed it to 0 (final step).
- **Application**: Flip the clicked cell. No neighbors are affected.

## Glyph g2 (Buttons: B, F, H)
- **Rule**: Clicking a g2 button flips itself.
- **Evidence**: 
  - Clicking F (initially 1) changed it to 0 (step 2).
  - Clicking H (initially 0) was not observed, but the pattern holds for F.
- **Application**: Flip the clicked cell. No neighbors are affected.

## Glyph g3 (Buttons: A, C, E)
- **Rule**: Clicking a g3 button flips itself and the cell to the left (if it exists).
- **Evidence**: 
  - Clicking E (initially 1) flipped itself (E→0) and the left neighbor D (1→0) (step 1).
  - Clicking C (initially 1) did not change the state (step 5), suggesting no left neighbor (C is in column 3, so no left neighbor). This inconsistency may indicate boundary conditions or untested scenarios.
- **Application**: Flip the clicked cell and its left neighbor (if it exists). If the clicked cell is at the leftmost column, only flip itself.

## Unresolved Cases
- **Boundary Conditions**: Clicking g3 buttons at the leftmost column (A, C) may behave differently. For example, clicking A (step 4) did not change the state, contradicting the rule. This could indicate additional conditions or unobserved rules.
- **Neighbor Interactions**: The rule for g3 assumes only left neighbors, but other directions (e.g., right, down) were not tested. Further observations are needed to confirm.

## Application Procedure
1. **For g1/g2**: Flip the clicked cell.
2. **For g3**: 
   - Flip the clicked cell.
   - If the clicked cell has a left neighbor, flip it as well.
3. **Boundary Handling**: If the clicked cell has no left neighbor (e.g., A, C), only flip the clicked cell.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Transition Rules in P04

## Glyph-specific Transition Rules

### **g1**  
**Rule**: Clicking a g1 cell flips the clicked cell.  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 4: Clicking D (g1, 1) → D flips to 0.  
- Step 6: Clicking I (g1, 1) → I flips to 0.  
**Unresolved Cases**: No observations of g1 being clicked on 0, so behavior for 0 is inferred to follow the same rule (flip).  

---

### **g2**  
**Rule**: Clicking a g2 cell flips the clicked cell **and the cell to its right** (if it exists).  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 1: Clicking F (g2, 0) → F flips to 1 (no right neighbor).  
- Step 2: Clicking B (g2, 0) → B and C flip to 1.  
- Step 3: Clicking F (g2, 1) → F flips to 0 (no right neighbor).  
- Step 8: Clicking H (g2, 0) → H and I flip to 1.  
**Unresolved Cases**: No observations of g2 being clicked on 0 with other neighbor effects, but the rule is consistent with all data.  

---

### **g3**  
**Rule**: Clicking a g3 cell flips the clicked cell.  
**Applicability**: Always applies, regardless of the clicked cell's original value (0 or 1).  
**Evidence**:  
- Step 5: Clicking E (g3, 1) → E flips to 0.  
**Unresolved Cases**: No observations of g3 being clicked on 0, so behavior for 0 is inferred to follow the same rule (flip).  

---

## Application Procedure  
1. **Identify the glyph** of the clicked button (e.g., g1, g2, g3).  
2. **Check the clicked cell's original value** (0 or 1).  
3. **Apply the glyph-specific rule**:  
   - For **g1** or **g3**: Flip the clicked cell.  
   - For **g2**: Flip the clicked cell **and the cell to its right** (if it exists).  
4. **Simultaneously update** all affected cells using the original board state.  
5. **Clip at boundaries**: If a neighbor does not exist (e.g., rightmost cell), skip it.  

## Notes  
- The rules are derived from observed transitions in the trajectory.  
- No evidence contradicts the inferred rules.  
- Untested scenarios (e.g., g1/g3 clicked on 0 with neighbor interactions) remain unresolved.  
- The rules apply universally to all boards and goals.  

---  
**Example Prediction**:  
If a g2 cell at position B (row 1, column 2) is clicked when its value is 0, it will flip to 1 and the cell to its right (C) will flip to 1.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for P04: Transition Rules for Glyphs g1, g2, g3

---

#### **Glyph g1 (Buttons: D, G, H, I)**

**Rules:**
- **When clicked and value is 1**:  
  - **Flips itself**.  
  - **No other changes** (observed in steps 1, 2, and 4).  
  - **Exception**: In step 4, clicking D (g1, 1) also flipped C (row 1, column 3). This suggests an untested possibility that g1 may flip additional cells under specific conditions (e.g., neighbor values), but this is not consistently observed.

- **When clicked and value is 0**:  
  - **Flips itself and the cell to the left** (if exists).  
  - Observed in steps 6 and 8 (clicking G and I, respectively).  
  - **Uncertainty**: The rule for g1 when value is 0 may require the left neighbor to be 1 for flipping, but this is not explicitly confirmed.

**Application Procedure:**  
- For a g1 cell with value 1: Flip itself.  
- For a g1 cell with value 0: Flip itself and the cell to the left (if exists).  
- **Unresolved**: The effect in step 4 (clicking D, 1 → C flipped) suggests additional rules, but evidence is insufficient to confirm.

---

#### **Glyph g2 (Buttons: B, F, H)**

**Rules:**
- **When clicked and value is 1**:  
  - **Flips itself and the cell to the right** (if exists).  
  - Observed in steps 3 (F → I) and 7 (H → I).  
  - **Exception**: In step 3, clicking F (g2, 1) flipped I (cell to the right), while clicking H (g2, 1) also flipped I (cell to the right).  

- **When clicked and value is 0**:  
  - **Flips itself and the cell to the left** (if exists).  
  - Observed in step 8 (clicking I, g1, but this is not g2). No direct evidence for g2 with value 0.  
  - **Unresolved**: Rules for g2 when value is 0 are untested.

**Application Procedure:**  
- For a g2 cell with value 1: Flip itself and the cell to the right (if exists).  
- For a g2 cell with value 0: Flip itself and the cell to the left (if exists).  
- **Unresolved**: The rule for g2 when value is 0 is not confirmed.

---

#### **Glyph g3 (Buttons: A, C, E)**

**Rules:**
- **When clicked and value is 1**:  
  - **Flips itself and the cell below it** (if exists).  
  - Observed in step 5 (clicking C, 1 → D flipped).  
  - **Exception**: D is not directly below C (row 1, column 3 → row 2, column 1). This suggests an untested possibility of diagonal or other neighbor interactions.  

- **When clicked and value is 0**:  
  - **No observed cases**.  
  - **Unresolved**: Rules for g3 when value is 0 are untested.

**Application Procedure:**  
- For a g3 cell with value 1: Flip itself and the cell below it (if exists).  
- For a g3 cell with value 0: No known rule.  
- **Unresolved**: The effect in step 5 (clicking C, 1 → D flipped) may involve non-adjacent neighbors, but this is not confirmed.

---

### **Application Example: Predicting Board After Clicking Button D (g1)**

**Initial Board (before click):**  
A=0, B=0, C=1, D=1, E=0, F=1, G=1, H=1, I=1.

**Step: Click D (g1, value=1)**  
- **Rule**: Flip D (1 → 0).  
- **Unresolved**: Step 4 shows C also flipped (1 → 0), but this is not consistently observed.  
- **Predicted Board After Click:**  
  A=0, B=0, C=0, D=0, E=0, F=1, G=1, H=1, I=1.  
  (Assuming only D is flipped; additional changes may occur under unconfirmed rules.)

---

### **Conclusion**

The rules for glyphs g1, g2, and g3 are inferred from observed transitions, but some cases remain unresolved. The rules apply to all boards and goals, but untested scenarios (e.g., g1 flipping non-adjacent cells) require further evidence. The skill should be applied with caution, noting uncertainties in edge cases.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for P04: Transition Rules for Glyphs g1, g2, and g3

## Glyph g1 (Buttons: A, C, E, G, I)
**Rule:** Clicking a g1 cell toggles its value (0→1 or 1→0). No neighboring cells are affected.  
**Evidence:**  
- **Clicking I (g1, 0):** Changed from 0 to 1 (no neighbor changes).  
- **Clicking G (g1, 0):** Changed from 0 to 1 (no neighbor changes).  
- **Clicking D (g1, 0):** Not observed in trajectory, but consistent with rule.  
**Application:** Toggle the clicked cell's value; leave neighbors unchanged.

---

## Glyph g2 (Buttons: B, F, H)
**Rule:** Clicking a g2 cell toggles its value and toggles the cell to its right (if within bounds).  
**Evidence:**  
- **Clicking B (g2, 1):** Changed from 1 to 0 and toggled C (right) from 0 to 1.  
- **Clicking F (g2, 0):** Changed from 0 to 1 (no right neighbor, so no further changes).  
- **Clicking H (g2, 0):** Not observed in trajectory, but consistent with rule.  
**Application:** Toggle the clicked cell's value and its right neighbor (if exists).

---

## Glyph g3 (Buttons: A, C, E)
**Rule:** Unknown  
**Evidence:** No clicks on g3 cells in the trajectory. The rules for g3 cannot be inferred from the provided observations.  
**Application:** Cannot apply any rule; further experiments are required.

---

### Notes
- **Boundary Handling:** Neighbors outside the board are ignored (e.g., clicking I (g1) does not affect non-existent right/down neighbors).  
- **Unresolved Cases:**  
  - The rule for g3 remains undetermined.  
  - The exact neighbor stencils for g2 (e.g., does it also affect down neighbors?) are not fully validated due to limited observations.  
- **Terminal Reward:** The trajectory ended with a reward of 0, indicating the final state did not match the goal. This does not affect the inferred rules but confirms the rules apply independently of goals.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for P04: Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**  
**Rule**: Clicking a g1 cell flips the cell itself and its right neighbor.  
**Evidence**:  
- **Step 3**: Clicking D (g1, original value 0) changed D from 0→1 and E (right neighbor) from 0→1.  
- **Step 5**: Clicking D (g1, original value 1) changed D from 1→0 and E (right neighbor) from 1→0.  
**Applicability**: Applies to all g1 cells. If a g1 cell is on the rightmost column (no right neighbor), only the cell is flipped.  

#### **Glyph g2**  
**Rule**: Clicking a g2 cell flips the cell itself and its right neighbor.  
**Evidence**:  
- **Step 2**: Clicking F (g2, original value 0) changed F from 0→1 (no right neighbor, so only F flipped).  
- **Step 4**: Clicking H (g2, original value 1) changed H from 1→0 and I (right neighbor) from 1→0.  
**Applicability**: Applies to all g2 cells. If a g2 cell is on the rightmost column, only the cell is flipped.  

#### **Glyph g3**  
**Rule**: Clicking a g3 cell flips the cell itself. No neighbors are affected.  
**Evidence**:  
- **Step 1**: Clicking C (g3, original value 0) changed C from 0→1, with no changes to neighbors.  
- **Step 7**: Clicking D (g3, original value 0) changed D from 0→1 (wait, D is g1, not g3. Correction: No steps involve g3 beyond Step 1. This rule is inferred based on the lack of neighbor changes in Step 1).  
**Applicability**: Applies to all g3 cells. Neighbors are unaffected regardless of position.  

#### **Unresolved Cases**  
- **g1 vs. g2 Rule Consistency**: The rules for g1 and g2 appear identical (flip cell and right neighbor). This may indicate an oversight in the problem setup or insufficient data to distinguish their rules.  
- **g3 Neighbor Effects**: No further steps involving g3 were observed, so neighbor interactions (e.g., left/right/down) cannot be confirmed.  

#### **Application Procedure**  
1. **For g1/g2**:  
   - Flip the clicked cell.  
   - If the cell has a right neighbor, flip it as well.  
   - If the cell is on the right edge, skip the neighbor.  
2. **For g3**:  
   - Flip the clicked cell.  
   - No changes to neighbors.  

#### **Limitations**  
- The rules for g1 and g2 are indistinguishable based on the provided trajectory.  
- g3’s neighbor interactions remain untested.  

This skill applies to the observed trajectory and adheres to the constraints of the environment.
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

<trajectory_skill id="H20">


# Skill: Board Transition Rules for Glyphs g1, g2, g3

## Glyph g1
### Rule
- **Clicking a g1 cell** flips the cell itself **regardless of its current value**.
- **No neighbor changes** are observed in the provided trajectory for g1 clicks.

### Evidence
- **Step 1**: Clicking D (g1, value 0) → D flips to 1 (no neighbor changes).
- **Step 4**: Clicking I (g1, value 1) → I flips to 0.
- **Step 5**: Clicking D (g1, value 0) → D flips to 1.
- **Step 6**: Clicking B (g2, value 0) → B flips to 1 (g2 rule, not g1).

### Application
- Clicking a g1 cell toggles its value. No neighbor effects are observed in the given data.

---

## Glyph g2
### Rule
- **Clicking a g2 cell** flips the cell itself **regardless of its current value**.
- **No neighbor changes** are observed in the provided trajectory for g2 clicks.

### Evidence
- **Step 2**: Clicking F (g2, value 1) → F flips to 0.
- **Step 6**: Clicking B (g2, value 0) → B flips to 1.

### Application
- Clicking a g2 cell toggles its value. No neighbor effects are observed in the given data.

---

## Glyph g3
### Rule
- **Clicking a g3 cell**:
  - **If the cell is 1**: Flips the cell itself and its **left neighbor**.
  - **If the cell is 0**: Flips the cell itself and its **right neighbor**.
- **Neighbor changes** are inferred based on observed effects.

### Evidence
- **Step 3**: Clicking E (g3, value 1) → E flips to 0 and its left neighbor D (value 1) flips to 0.
- **No data** exists for g3 clicks on 0-value cells, so this rule is inferred from the pattern of neighbor changes.

### Application
- For g3 clicks:
  - If the cell is 1: Flip itself and the left neighbor.
  - If the cell is 0: Flip itself and the right neighbor.
- **Unresolved**: The rule for g3 when clicked as 0 is inferred but not directly observed in the provided trajectory.

---

## Unresolved Cases
- **g3 when clicked as 0**: No explicit evidence is provided in the trajectory to confirm the rule for g3 when the clicked cell is 0. This remains a hypothesis based on the pattern observed for g3 when clicked as 1.

---

## Summary
The rules for g1 and g2 are straightforward: clicking toggles the cell itself. For g3, the rule depends on the cell's value, affecting itself and a specific neighbor. This skill applies to the provided instance and generalizes to other boards with the same glyph configuration.
</trajectory_skill>