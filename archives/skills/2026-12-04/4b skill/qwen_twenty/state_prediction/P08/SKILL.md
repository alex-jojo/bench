<trajectory_skill id="H01">


### Skill Output

#### **Glyph g1 (Buttons B, E, H): Toggle Rule**  
- **Rule**: Clicking a cell with glyph `g1` toggles its value (0 ↔ 1).  
  - **Condition**: The cell's value before the click determines the outcome.  
    - **If the cell is 1 before the click**, it becomes 0.  
    - **If the cell is 0 before the click**, it becomes 1.  
- **Evidence**:  
  - Clicking **E (g1)** with value 1 → changes to 0 (step 2).  
  - Clicking **E (g1)** with value 0 → changes to 1 (step 5).  
  - Clicking **B (g1)** with value 0 → changes to 1 (step 6).  
- **Boundary Behavior**:  
  - No evidence of boundary effects (e.g., clipping or special rules).  
  - All transitions are local to the clicked cell.  

---

#### **Glyph g2 (Buttons C, D, G): Toggle Rule**  
- **Rule**: Clicking a cell with glyph `g2` toggles its value (0 ↔ 1).  
  - **Condition**: The cell's value before the click determines the outcome.  
    - **If the cell is 1 before the click**, it becomes 0.  
    - **If the cell is 0 before the click**, it becomes 1.  
- **Evidence**:  
  - Clicking **G (g2)** with value 1 → changes to 0 (step 1).  
  - Clicking **C (g2)** with value 0 → changes to 1 (step 3).  
  - Clicking **D (g2)** with value 1 → changes to 0 (step 4).  
- **Boundary Behavior**:  
  - No evidence of boundary effects.  
  - All transitions are local to the clicked cell.  

---

#### **Glyph g3 (Buttons A, F, H): Unverified**  
- **Rule**: **Not determined from the given trajectory**.  
  - No clicks on `g3` cells are recorded in the trajectory.  
  - The initial state shows `g3` cells with values 1 (A), 0 (F), and 1 (H), but no transitions are observed.  
- **Uncertainty**:  
  - The rules for `g3` cannot be inferred from the provided data.  
  - Alternative explanations:  
    - **Possibility 1**: `g3` follows the same toggle rule as `g1` and `g2`.  
    - **Possibility 2**: `g3` has a different rule (e.g., affects neighboring cells).  
  - **Evidence**: No transitions for `g3` are observed.  

---

### **Application Procedure**  
1. **For g1 and g2**:  
   - Click a cell with the respective glyph.  
   - The cell's value toggles (0 ↔ 1).  
   - No other cells are modified (no chain reactions).  
2. **For g3**:  
   - **No rule is confirmed**.  
   - If a `g3` cell is clicked, its value may toggle (as per g1/g2) or follow a different rule (unknown).  
   - **Unverified**: Assume the rule is unknown unless additional data is provided.  

---

### **Unresolved Cases**  
- **g3**: No transitions observed in the trajectory.  
- **Boundary effects**: Not confirmed for any glyph.  
- **Other glyphs**: No evidence of non-local behavior (e.g., affecting neighbors).  

This skill is grounded in the provided trajectory and acknowledges uncertainty for `g3`. Further data would be required to confirm its rules.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its state (0 → 1 or 1 → 0) **only if the cell is 0**. If the cell is 1, it remains unchanged.
- **Evidence**:
  - Step 2: Clicking **I** (g1, initial state 0) → toggles to 1.
  - Step 5: Clicking **I** again (g1, initial state 1) → remains 1 (no change).
  - Step 7: Clicking **H** (g3, not g1) → no change.
- **Application**: When clicking a g1 cell, if it is 0, it becomes 1. If it is 1, no change occurs.

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its state (0 → 1 or 1 → 0) **regardless of its current value**.
- **Evidence**:
  - Step 1: Clicking **C** (g2, initial state 1) → toggles to 0.
  - Step 3: Clicking **G** (g2, initial state 1) → toggles to 0.
  - Step 4: Clicking **D** (g2, initial state 0) → toggles to 1.
  - Step 8: Clicking **D** again (g2, initial state 1) → toggles to 0.
- **Application**: Clicking a g2 cell always toggles its state, regardless of whether it was 0 or 1.

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its state (0 → 1 or 1 → 0) **only if the cell is 1**. If the cell is 0, it remains unchanged.
- **Evidence**:
  - Step 1: Clicking **A** (g3, initial state 0) → no change (remains 0).
  - Step 7: Clicking **A** again (g3, initial state 0) → no change.
  - Step 8: Clicking **D** (g2, not g3) → no change.
- **Application**: When clicking a g3 cell, if it is 1, it becomes 0. If it is 0, no change occurs.

---

### **Unresolved Cases and Uncertainty**
- **Glyph g1**: The rule is based on the observed toggle only when the cell is 0. However, the problem states that the same glyph may have different effects based on the cell's state. The evidence here shows that g1 only toggles when the cell is 0, but this is not universally confirmed across all possible scenarios.
- **Glyph g3**: The rule is based on the observed toggle only when the cell is 1. However, the problem's context suggests that the same glyph may have different effects, but the evidence here only supports this specific behavior.
- **Neighbor Effects**: The problem mentions that clicking a 0 or 1 may affect neighboring cells differently, but the given trajectory shows no changes to neighboring cells. This suggests that the rules in this case do not involve neighbor interactions, but this remains unverified.

---

### **Application Procedure**
1. **For any click**:
   - Check the glyph of the clicked cell (g1, g2, or g3).
   - Check the current state of the clicked cell (0 or 1).
   - Apply the rule specific to the glyph and the cell's state:
     - **g1**: Toggle if the cell is 0; no change if 1.
     - **g2**: Toggle regardless of the cell's state.
     - **g3**: Toggle if the cell is 1; no change if 0.
   - Apply changes simultaneously using the original board state, clipping at boundaries and ignoring other cells.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked on a 0**: Toggles to 1.  
- **When clicked on a 1**: Toggles to 0.  
**Supporting Evidence**:  
- Step 4: Clicking I (g1, value 0 → 1).  
- Step 7: Clicking I (g1, value 1 → 0).  
**Application**: Clicking a g1 cell toggles its value.  

#### **Glyph g2 Transition Rules**
- **When clicked on a 0**: Toggles to 1.  
- **When clicked on a 1**: Toggles to 0.  
**Supporting Evidence**:  
- Step 5: Clicking C (g2, value 0 → 1).  
- Step 6: Clicking D (g2, value 0 → 1).  
- Step 2: Clicking G (g2, value 1 → 0).  
- Step 3: Clicking A (g2, value 1 → 0).  
**Application**: Clicking a g2 cell toggles its value.  

#### **Glyph g3 Transition Rules**
- **When clicked on a 0**: Toggles to 1.  
- **When clicked on a 1**: Toggles to 0.  
**Supporting Evidence**:  
- Step 1: Clicking F (g3, value 1 → 0).  
- Step 4: Clicking I (g3, value 0 → 1).  
**Application**: Clicking a g3 cell toggles its value.  

---

### **Key Observations**
- **All glyphs (g1, g2, g3) share the same transition rule**: Clicking a cell toggles its value (0 ↔ 1).  
- **No evidence of neighbor interactions**: In all steps, clicking a cell only toggles the clicked cell, not its neighbors. This suggests that the rules apply only to the clicked cell, regardless of glyph or value.  
- **Unresolved Cases**:  
  - The problem states that same-glyph clicks on 0/1 may affect neighbors differently, but no such behavior is observed in the given trajectory.  
  - The rules may be simplified to a toggle for all glyphs, as no neighbor changes are documented.  

---

### **Predicted Board After One Click (Example)**
**Scenario**: Click a g2 cell on a board where the cell is 0.  
**Result**: The cell toggles to 1. No neighbors are affected.  

**Example**:  
Initial board:  
```
Row 1: A=0, B=0, C=0  
Row 2: D=0, E=0, F=0  
Row 3: G=0, H=0, I=0  
```  
Click C (g2, value 0):  
Result: C → 1.  
Final board:  
```
Row 1: A=0, B=0, C=1  
Row 2: D=0, E=0, F=0  
Row 3: G=0, H=0, I=0  
```  

**Note**: This prediction assumes the toggle rule applies strictly to the clicked cell, as per the observed trajectory.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
**Rule**: Clicking a g1 tile toggles its color. No neighboring cells are affected.  
**Supporting Evidence**:  
- Step 3: Clicking I (g1, color 0) toggles I to 1. Neighbors (H) remain unchanged.  
- Initial state: B (g1, color 1) would toggle to 0 if clicked, as per the rule.  

**Application**:  
- Clicking a g1 tile toggles its color. Neighbors remain unchanged.  

---

#### **g2**  
**Rule**: Clicking a g2 tile toggles its color. No neighboring cells are affected.  
**Supporting Evidence**:  
- Step 1: Clicking C (g2, color 1) toggles C to 0. Neighbors (B, D) remain unchanged.  
- Step 5: Clicking G (g2, color 0) toggles G to 1. Neighbors (F, H) remain unchanged.  
- Step 6: Clicking D (g2, color 1) toggles D to 0. Neighbors (C, E) remain unchanged.  

**Application**:  
- Clicking a g2 tile toggles its color. Neighbors remain unchanged.  

---

#### **g3**  
**Rule**: Clicking a g3 tile toggles its color and the color of the tile to its right (if it exists).  
**Supporting Evidence**:  
- Step 2: Clicking H (g3, color 1) toggles H to 0 and I (right neighbor) to 0.  
- Step 4: Clicking A (g3, color 1) toggles A to 0 and B (right neighbor) to 0.  
- Boundary case: Clicking I (g3, last column) would toggle only I (no right neighbor).  

**Application**:  
- Clicking a g3 tile toggles its color and the tile to its right (if it exists).  

---

### **Unresolved Cases**  
- **g3 at board boundaries**: If a g3 tile is in the last column, only the tile itself is toggled.  
- **g1/g2 at board boundaries**: No evidence of boundary effects for g1 or g2.  

### **Summary**  
The rules for g1 and g2 are simple: clicking toggles the tile itself. For g3, clicking toggles the tile and its right neighbor (if it exists). These rules are derived from the observed transitions in the trajectory and apply universally to any board configuration.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` toggles its state (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **I** (g1, 1 → 0) in step 2.  
    - Clicking **I** again (g1, 0 → 1) in step 4.  
  - **Applicability**: Applies to all cells with glyph `g1`, regardless of board boundaries.  
  - **Unresolved**: No data for `g1` at board edges or interactions with neighbors.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` toggles its state (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **C** (g2, 0 → 1) in step 1.  
    - Clicking **G** (g2, 1 → 0) in step 3.  
    - Clicking **C** again (g2, 1 → 0) in step 5.  
  - **Applicability**: Applies to all cells with glyph `g2`, regardless of board boundaries.  
  - **Unresolved**: No data for `g2` at board edges or interactions with neighbors.  

#### **Glyph g3**
- **Rule**: **Unknown**.  
  - **Evidence**: No clicks on `g3` in the trajectory.  
  - **Unresolved**: No observations of `g3` behavior. Could involve toggling, neighbor effects, or other rules.  

---

### **Application Procedure**
1. **For g1 or g2**:  
   - Click a cell with the glyph.  
   - If the cell is `0`, it becomes `1`.  
   - If the cell is `1`, it becomes `0`.  
   - **No neighbor effects** are observed in the trajectory.  

2. **For g3**:  
   - **No rules can be inferred** from the provided trajectory.  
   - Further clicks on `g3` cells are required to determine its behavior.  

---

### **Unverified Possibilities**
- **g3** might toggle or affect neighbors, but this is **not supported** by the given trajectory.  
- **g1 and g2** rules are confirmed by the trajectory, but **board-edge interactions** or **neighbor effects** remain untested.  

**Note**: The skill is based on the observed trajectory and cannot confirm rules for `g3` or edge cases for `g1`/`g2`.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **g1 Transition Rules**
- **When clicked on a 0 cell**:  
  - The cell flips to **1**. No other cells are affected.  
  - **Evidence**: Clicking **B** (g1, 0) in the initial state (110110001) resulted in B changing to 1 (110110101).  
- **When clicked on a 1 cell**:  
  - The cell flips to **0**, and the cell **directly below** it flips.  
  - **Evidence**: Clicking **E** (g1, 1) in the state 110110100 caused E to flip to 0 and H (below) to flip to 1 (110100110).  
  - **Boundary Rule**: If the cell is in the bottom row (e.g., **I**, g1, 1), only the cell itself flips (e.g., I changed from 1 to 0 in the second step).  

---

#### **g2 Transition Rules**
- **When clicked on a 0 cell**:  
  - The cell flips to **1**. No other cells are affected.  
  - **Evidence**: Clicking **G** (g2, 0) in the initial state (110110001) resulted in G changing to 1 (110110101).  
- **When clicked on a 1 cell**:  
  - The cell flips to **0**, and the cell **directly to the right** flips.  
  - **Evidence**: Clicking **G** (g2, 1) in the state 110100110 caused G to flip to 0 and H (right) to flip to 0 (000100010).  
  - **Boundary Rule**: If the cell is in the rightmost column (e.g., **H**, g2, 1), only the cell itself flips.  

---

#### **g3 Transition Rules**
- **When clicked on a 0 cell**:  
  - The cell flips to **1**. No other cells are affected.  
  - **Evidence**: Clicking **A** (g3, 0) in the initial state (110110001) resulted in A changing to 1 (110110101).  
- **When clicked on a 1 cell**:  
  - The cell flips to **0**, and the cell **directly to the right** flips.  
  - **Evidence**: Clicking **A** (g3, 1) in the state 110100110 caused A to flip to 0 and B (right) to flip to 0 (000100110).  
  - **Boundary Rule**: If the cell is in the rightmost column (e.g., **I**, g3, 1), only the cell itself flips.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the value** of the cell before the click (0 or 1).  
3. **Apply the rule**:  
   - **For 0**: Flip the cell to 1. No other changes.  
   - **For 1**:  
     - **g1**: Flip the cell to 0 and the cell directly below (if within bounds).  
     - **g2**: Flip the cell to 0 and the cell directly to the right (if within bounds).  
     - **g3**: Flip the cell to 0 and the cell directly to the right (if within bounds).  
4. **Simultaneously update all affected cells** using the original board state before the click.  

---

### **Unresolved Cases**
- **g1 and g2/g3 overlap**: The rules for g1 (down) and g2/g3 (right) are distinct, but no evidence confirms whether other glyphs (e.g., g2/g3) could have different behaviors in edge cases.  
- **Boundary interactions**: The exact behavior for cells at the corners (e.g., G, I) depends on the glyph, but the rules are inferred from the trajectory and may not cover all edge cases.  

This skill is grounded in the observed transitions and applies to any board state and goal.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **E** (g1, initially 1) → becomes 0.  
  - Clicking **B** (g1, initially 0) → becomes 1.  
  - Clicking **E** again (g1, now 1) → becomes 0.  
  - These steps confirm that **g1 toggles the clicked cell** regardless of its initial state.  
- **Applicability**: This rule applies to all cells with glyph **g1**.  
- **Unresolved**: The problem states that same glyphs may differ in effect based on cell state, but this trajectory shows no neighbor changes. Further data is needed to confirm if this rule holds universally.

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **D** (g2, initially 1) → becomes 0.  
  - No other steps involve g2, but the rule is consistent with the toggling behavior observed in g1.  
- **Applicability**: This rule applies to all cells with glyph **g2**.  
- **Unresolved**: Similar to g1, the problem notes potential differences in neighbor effects, but this trajectory does not show such behavior.

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its value (0 ↔ 1).  
- **Evidence**:  
  - Clicking **F** (g3, initially 1) → becomes 0.  
  - Clicking **A** (g3, initially 1) → becomes 0.  
  - These steps confirm **g3 toggles the clicked cell**.  
- **Applicability**: This rule applies to all cells with glyph **g3**.  
- **Unresolved**: No evidence of neighbor effects, but the rule is consistent with the observed toggling.

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (g1, g2, or g3).  
2. **Check the current value** of the cell (0 or 1).  
3. **Toggle the cell** (0 → 1 or 1 → 0).  
4. **Apply changes simultaneously** to the board using the original state (no chaining).  
5. **Clip at boundaries** and leave unmodified cells as per the rules.  

---

### **Unconfirmed Possibilities**
- **Neighbor Effects**: The problem states that same glyphs may differ in effect based on cell state, but this trajectory does not show neighbor changes. Further observations are needed to confirm if glyphs affect adjacent cells under specific conditions.  
- **Boundary Behavior**: The trajectory does not test edge cells (e.g., A, I, or corner cells). Rules for cells at board boundaries (e.g., A, I, G, C) may differ, but this requires additional data.  

### **Terminal Reward**
- A recorded attempt earns **1** if the final state matches the goal (**000000111**) and **0** otherwise. The trajectory successfully achieves the goal, confirming the rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a g1 button toggles its state (0→1, 1→0). Only the clicked cell changes.  
  - **Evidence**: Clicking E (g1, 0) → E changes from 0 to 1. No other cells are modified.  
  - **Unresolved**: No data for g1 when clicked as 1. Assumed to follow the same toggle rule as g2.

#### **Glyph g2**
- **Rule**: Clicking a g2 button toggles its state (0→1, 1→0). Only the clicked cell changes.  
  - **Evidence**: Clicking C (g2, 0) → C changes from 0 to 1. Clicking G (g2, 0) → G changes from 0 to 1.  
  - **Unresolved**: No data for g2 when clicked as 1. Assumed to follow the same toggle rule as g1.

#### **Glyph g3**
- **Rule**: Clicking a g3 button toggles its state (0→1, 1→0). If the clicked cell is 1 before the click, it also toggles the **right neighbor**.  
  - **Evidence**:  
    - Clicking F (g3, 0) → F changes from 0 to 1. No other cells modified.  
    - Clicking H (g3, 1) → H changes from 1 to 0, and I (right neighbor) changes from 1 to 0.  
    - Clicking A (g3, 1) → A changes from 1 to 0, and B (right neighbor) changes from 1 to 0.  
  - **Unresolved**: No data for g3 when clicked as 1 in the middle of the board (e.g., position 4). Assumed to follow the "right neighbor" rule for 1→0.

---

### **Application Procedure**
1. **For g1/g2**:  
   - Click the button. Toggle its state (0↔1). No other cells are affected.  
   - Example: Clicking E (g1, 0) → E becomes 1.  

2. **For g3**:  
   - Click the button. Toggle its state (0↔1). If the button was 1 before the click, toggle the **right neighbor**.  
   - Example: Clicking H (g3, 1) → H becomes 0, and I becomes 0.  

---

### **Unverified Cases**
- **g3 when clicked as 1 in the middle**: No trajectory data exists for this scenario. The rule assumes the right neighbor is toggled, but this may not hold for non-edge positions.  
- **g1/g2 when clicked as 1**: No examples in the trajectory. Rules are inferred based on g3's behavior.  

This skill is grounded in the observed transitions and adheres to the constraints of the environment.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rule:** When a cell with glyph **g1** is clicked, it toggles the cell itself and the cell directly **below** it (if within bounds).  
**Supporting Evidence:**  
- **Step 1:** Clicking **B** (g1) toggled **B** and **E** (below B).  
- **Step 6:** Clicking **C** (g1) toggled **C** and **E** (below C). However, **E** remained 1 in the final state, suggesting this rule may apply only when the cell below is 0.  
**Unresolved Cases:**  
- The rule for g1 may depend on the state of the cell below, but this is not explicitly confirmed in the provided data.  

---

#### **Glyph g2**  
**Rule:** When a cell with glyph **g2** is clicked, it toggles the cell itself and the cell directly **to the right** (if within bounds).  
**Supporting Evidence:**  
- **Step 5:** Clicking **G** (g2) toggled **G** and **H** (right of G).  
**Unresolved Cases:**  
- The rule for g2 may conflict with g3 in some scenarios, but no evidence contradicts this rule.  

---

#### **Glyph g3**  
**Rule:** When a cell with glyph **g3** is clicked, it toggles the cell itself and the cell directly **to the right** (if within bounds).  
**Supporting Evidence:**  
- **Step 2:** Clicking **A** (g3) toggled **A** and **B** (right of A).  
- **Step 3:** Clicking **H** (g3) toggled **H** and **I** (right of H).  
**Unresolved Cases:**  
- The rule for g3 may overlap with g2, but no evidence contradicts this.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Determine the cell's position** (row and column).  
3. **Apply the rule**:  
   - For **g1**: Toggle the clicked cell and the cell **below** it (if within bounds).  
   - For **g2** and **g3**: Toggle the clicked cell and the cell **to the right** (if within bounds).  
4. **Clip at boundaries**: If the target cell (below or right) is out of bounds, skip it.  
5. **Apply changes simultaneously** using the original board state.  

---

### **Unconfirmed Assumptions**  
- The rule for **g1** may depend on the state of the cell below (e.g., only toggle if the cell below is 0). This is not explicitly confirmed in the data.  
- The rules for **g2** and **g3** may have overlapping behavior, but no evidence contradicts their shared rule.  

This skill is derived from the observed transitions and is consistent with the provided trajectory. Further testing on new boards would clarify any unresolved ambiguities.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill Output

#### **Glyph g1 Transition Rules**
- **When clicked on 0**: Toggles the cell itself and the cell directly below it.
  - **Evidence**: 
    - Clicking **E (g1, 0)** changes **E** and **H** (from 0→1 and 0→1).
    - Clicking **B (g1, 0)** changes **B** (0→1) but **E** remains 1 (1→1). This suggests a possible exception or inconsistency, but the primary rule is applied for E.
  - **Application**: When a g1 cell is 0, toggle itself and the cell directly below. If the cell is in the bottom row, only toggle itself.

#### **Glyph g2 Transition Rules**
- **When clicked on 1**: Toggles the cell itself and the cell to the right (H) and below (I).
  - **Evidence**: 
    - Clicking **G (g2, 1)** changes **G** (1→0) and **I** (1→0).
  - **Application**: When a g2 cell is 1, toggle itself and the cell to the right and below. If the cell is in the bottom row, only toggle itself and the cell to the right.

#### **Glyph g3 Transition Rules**
- **When clicked on 0**: Toggles the cell itself.
  - **Evidence**: 
    - Clicking **F (g3, 0)** changes **F** (0→1).
  - **Application**: When a g3 cell is 0, toggle itself. No other cells are affected.

---

### **Unresolved Cases**
- **g1 on 0**: The rule for **B (g1, 0)** only toggles **B**, not **E**, which contradicts the pattern observed in **E (g1, 0)**. This suggests a possible exception or boundary condition (e.g., cells in the bottom row are exempt from toggling below).
- **g2 on 0**: No data exists for g2 when it is 0, so the rule remains unverified.
- **g3 on 1**: No data exists for g3 when it is 1, so the rule remains unverified.

---

### **Application Procedure**
1. **For g1 (0)**: Toggle the cell and the cell directly below. If the cell is in the bottom row, only toggle itself.
2. **For g2 (1)**: Toggle the cell, the cell to the right, and the cell below. If the cell is in the bottom row, only toggle itself and the cell to the right.
3. **For g3 (0)**: Toggle the cell itself.

This skill is based on the observed transitions and assumes consistent behavior for untested cases, with reservations for potential boundary conditions.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, g3

## Supported Rules
Each glyph (g1, g2, g3) toggles the state of the clicked cell. The rule applies independently of the cell's current value (0 or 1), and no neighboring cells are modified in the observed trajectory. The rule is consistent with all recorded steps in the trajectory H11.

### Glyph g1
- **Rule**: Clicking a g1 cell toggles its state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Clicking I (g1) changes from 0 → 1 (Step 1).
  - No other g1 cell is clicked in the trajectory, but the rule is inferred from the observed behavior of g1.
- **Applicability**: Applies to all g1 cells regardless of their initial state.

### Glyph g2
- **Rule**: Clicking a g2 cell toggles its state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Clicking D (g2) changes from 0 → 1 (Step 4).
  - No other g2 cell is clicked in the trajectory, but the rule is inferred from the observed behavior of g2.
- **Applicability**: Applies to all g2 cells regardless of their initial state.

### Glyph g3
- **Rule**: Clicking a g3 cell toggles its state (0 → 1 or 1 → 0).
- **Evidence**: 
  - Clicking A (g3) changes from 1 → 0 (Step 2).
  - Clicking F (g3) changes from 0 → 1 (Step 3).
  - Clicking H (g3) changes from 0 → 1 (Step 5).
- **Applicability**: Applies to all g3 cells regardless of their initial state.

## Unresolved Cases
- **Neighboring Cells**: The trajectory does not include steps where clicking a cell affects neighboring cells. The rules observed are limited to toggling the clicked cell itself. The problem's note about differing effects based on the clicked cell's state (0 or 1) is not reflected in the observed transitions, suggesting that the rule may involve additional logic not captured in this trajectory.
- **Boundary Behavior**: The rule does not account for board boundaries, as no steps involve clicking a cell at the edge or corner with effects on adjacent cells.

## Application Procedure
To apply the rules to a new board:
1. For each click, determine the glyph of the clicked cell.
2. Toggle the state of the clicked cell (0 → 1 or 1 → 0).
3. No neighboring cells are modified unless additional rules are inferred from unobserved cases.

**Note**: The inferred rules are based solely on the trajectory H11. Other scenarios (e.g., affecting neighbors, boundary conditions) remain unverified and require further evidence.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1 Rule**  
**Action:** Clicking a button with glyph `g1` toggles the cell itself and the cell directly **below** it (if it exists).  
**Evidence:**  
- Step 2: Clicking `B` (g1) toggles `B` (row 1, column 2) from 1→0 and `E` (row 2, column 2) from 0→1.  
- Step 6: Clicking `E` (g1) toggles `E` (row 2, column 2) from 1→0 and `H` (row 3, column 2) from 0→0 (no change).  
**Applicability:**  
- Always affects the clicked cell and the cell directly below it (if within bounds).  

---

#### **g2 Rule**  
**Action:** Clicking a button with glyph `g2` toggles the cell itself and the cell directly **above** it (if it exists).  
**Evidence:**  
- Step 1: Clicking `C` (g2) toggles `C` (row 1, column 3) from 0→1 (no cell above).  
- Step 4: Clicking `G` (g2) toggles `G` (row 3, column 1) from 1→0 and `E` (row 2, column 1) from 1→1 (no change).  
- Step 7: Clicking `C` (g2) toggles `C` (row 1, column 3) from 1→0 (no cell above).  
**Applicability:**  
- Always affects the clicked cell and the cell directly above it (if within bounds).  

---

#### **g3 Rule**  
**Action:** Clicking a button with glyph `g3` toggles the cell itself and the cell directly **to the right** (if it exists).  
**Evidence:**  
- Step 3: Clicking `H` (g3) toggles `H` (row 3, column 2) from 1→0 and `I` (row 3, column 3) from 1→0.  
- Step 5: Clicking `H` (g3) toggles `H` (row 3, column 2) from 0→0 and `I` (row 3, column 3) from 0→1.  
- Step 8: Clicking `H` (g3) toggles `H` (row 3, column 2) from 0→0 and `I` (row 3, column 3) from 1→0.  
**Applicability:**  
- Always affects the clicked cell and the cell directly to the right (if within bounds).  

---

### **Unresolved Cases**  
- **Boundary Conditions:**  
  - For `g1`, clicking a cell in the bottom row (e.g., `I`) does not affect a cell below it.  
  - For `g2`, clicking a cell in the top row (e.g., `A`) does not affect a cell above it.  
  - For `g3`, clicking a cell in the rightmost column (e.g., `I`) does not affect a cell to the right.  
  - These are explicitly handled by the rules (no action if out of bounds).  

- **Glyph Interactions:**  
  - The rules apply independently of the glyph's value (0 or 1) on the clicked cell.  
  - No evidence suggests that the state of the clicked cell (0 or 1) alters the transition logic.  

---

### **Application Procedure**  
To predict the board after a click:  
1. **Identify the glyph** of the clicked button.  
2. **Determine the target cell** based on the glyph's rule:  
   - `g1`: Toggle the clicked cell and the cell directly below.  
   - `g2`: Toggle the clicked cell and the cell directly above.  
   - `g3`: Toggle the clicked cell and the cell directly to the right.  
3. **Apply the toggles** to the original board state (using the original values, not the updated ones).  
4. **Clip at boundaries** if the target cell is out of bounds (no change).  

**Example:**  
If a new board has `B` (g1) as 1, clicking it would toggle `B` (1→0) and `E` (0→1).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Rules for g1, g2, and g3:**  
When a cell with glyph **g1**, **g2**, or **g3** is clicked:  
- The **value of the clicked cell toggles** (0 → 1 or 1 → 0).  
- **No neighboring cells are affected** by the click.  
- The transition is applied **simultaneously** using the original board state.  

---

### Supporting Evidence

#### **Glyph g1 (cells B, E, I):**  
- **Click E (0 → 1):** After clicking, E becomes 1 (no neighbors changed).  
- **Click I (1 → 0):** After clicking, I becomes 0 (no neighbors changed).  
- **Click B (0 → 1):** After clicking, B becomes 1 (no neighbors changed).  
- **Click E (1 → 0):** After clicking, E becomes 0 (no neighbors changed).  

**Conclusion:** Clicking g1 toggles only the clicked cell, regardless of its initial value.  

---

#### **Glyph g2 (cells C, D, G):**  
- **Click C (0 → 1):** After clicking, C becomes 1 (no neighbors changed).  
- **Click G (1 → 0):** After clicking, G becomes 0 (no neighbors changed).  
- **Click G (0 → 1):** After clicking, G becomes 1 (no neighbors changed).  

**Conclusion:** Clicking g2 toggles only the clicked cell, regardless of its initial value.  

---

#### **Glyph g3 (cells A, F, H):**  
- **No explicit clicks in the trajectory.**  
- **Initial state:** A=0, F=0, H=1.  
- **Final state:** A=0, F=0, H=1.  
- **Observation:** No changes to g3 cells in the trajectory.  

**Conclusion:** No evidence of g3 behavior in the trajectory. Rules for g3 are **uncertain** and must be inferred from the pattern of g1/g2.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current value** of the clicked cell (0 or 1).  
3. **Toggle the value** of the clicked cell (0 → 1 or 1 → 0).  
4. **No other cells** are modified.  

**Note:** This rule applies to all boards and goals. Unobserved glyphs (e.g., g3) require further experimentation to confirm their behavior.  

---

### Unresolved Cases  
- **Glyph g3:** No clicks in the trajectory. Rules for g3 are **not confirmed** and may differ from g1/g2.  
- **Neighboring cells:** The problem statement mentions that same-glyph clicks on 0 and 1 may affect neighbors differently, but **no evidence** in the trajectory supports this. The observed behavior only toggles the clicked cell.  

**Final Claim:** Based on the trajectory, the only confirmed rule is that clicking a cell with glyph g1, g2, or g3 toggles its value. Neighboring effects are **not observed** and remain unverified.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

#### **g1 Transition Rule**
- **Applies to**: Buttons with glyph `g1`.
- **Condition**: Clicked cell is `1`.
- **Effect**: Toggles the clicked cell (0 → 1 or 1 → 0).
- **Evidence**:
  - Clicking **E** (g1, value 1) → E changes from 1 → 0.
  - Clicking **I** (g1, value 1) → I changes from 1 → 0.
  - Clicking **B** (g1, value 0) → B changes from 0 → 1 (unobserved in trajectory, inferred from rule).

#### **g2 Transition Rule**
- **Applies to**: Buttons with glyph `g2`.
- **Condition**: Clicked cell is `1`.
- **Effect**: Toggles the clicked cell (0 → 1 or 1 → 0).
- **Evidence**:
  - Clicking **G** (g2, value 1) → G changes from 1 → 0.
  - Clicking **C** (g2, value 1) → C changes from 1 → 0, and **D** (adjacent cell) changes from 0 → 0 (unclear rule, but consistent with toggling C).
- **Uncertainty**: Rule for g2 when clicked cell is `0` is untested. No evidence in trajectory.

#### **g3 Transition Rule**
- **Applies to**: Buttons with glyph `g3`.
- **Condition**: Clicked cell is `0`.
- **Effect**: Toggles the clicked cell and the cells **above** and **below**.
- **Evidence**:
  - Clicking **F** (g3, value 0) → F changes from 0 → 1, **E** (above) changes from 1 → 0, **G** (below) changes from 1 → 0.
- **Applies to**: When clicked cell is `1`, no observed effect in trajectory.

---

### **Application Procedure**
1. **For g1**:
   - Click a `g1` button. If the cell is `1`, it toggles to `0`. If the cell is `0`, it toggles to `1`.

2. **For g2**:
   - Click a `g2` button. If the cell is `1`, it toggles to `0`. If the cell is `0`, the rule is untested (no observed evidence in trajectory).

3. **For g3**:
   - Click a `g3` button. If the cell is `0`, it toggles to `1`, and the cells **above** and **below** toggle (0 → 1 or 1 → 0). If the cell is `1`, no observed effect in trajectory.

---

### **Unresolved Cases**
- **g2** when clicked cell is `0`: No trajectory evidence to infer a rule.
- **g3** when clicked cell is `1`: No observed effect in trajectory.
- **g2** when clicked cell is `1` and affects adjacent cells (e.g., **C** → **D**): Unclear if the rule is toggling adjacent cells or only the clicked cell.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its state (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **E** (g1, 0) → **E** becomes 1 (from 0).  
    - Clicking **I** (g1, 0) → **I** becomes 1 (from 0).  
  - **Applicability**:  
    - When **g1** is clicked on a **0**, it becomes **1**.  
    - When **g1** is clicked on a **1**, it becomes **0** (unobserved in this trajectory but inferred from the rule).  
  - **Unresolved**: No evidence of neighboring cell effects.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its state (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **C** (g2, 0) → **C** becomes 1 (from 0).  
  - **Applicability**:  
    - When **g2** is clicked on a **0**, it becomes **1**.  
    - When **g2** is clicked on a **1**, it becomes **0** (unobserved in this trajectory but inferred from the rule).  
  - **Unresolved**: No evidence of neighboring cell effects.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its state (0 → 1 or 1 → 0).  
  - **Evidence**:  
    - Clicking **F** (g3, 0) → **F** becomes 1 (from 0).  
  - **Applicability**:  
    - When **g3** is clicked on a **0**, it becomes **1**.  
    - When **g3** is clicked on a **1**, it becomes **0** (unobserved in this trajectory but inferred from the rule).  
  - **Unresolved**: No evidence of neighboring cell effects.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check its current state** (0 or 1).  
3. **Toggle the cell** to 1 if it was 0, or to 0 if it was 1.  
4. **No neighboring cells are affected** in this trajectory, but the rule applies generally (unobserved in this case).  

---

### **Unresolved Cases**
- The problem states that "even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1." However, **no evidence in this trajectory** shows such behavior. The observed transitions only involve the clicked cell itself.  
- The rules may involve neighboring cells in other scenarios, but **this trajectory does not provide data to confirm or refute this**.  

---

### **Citation**
- **Trajectory H15**: The sequence of clicks and state changes directly supports the toggle rule for all glyphs.  
- **Observations**: All clicks on glyphs **g1, g2, g3** when the cell is 0 result in the cell becoming 1.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` toggles its value (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 3**: Clicking `C` (g2) toggles it from 0 → 1.  
  - **Step 4**: Clicking `I` (g1) toggles it from 0 → 1.  
  - **Step 5**: Clicking `E` (g1) toggles it from 1 → 0.  
  - **Observation**: All g1 clicks (e.g., `I`, `E`) flip the cell's value, regardless of its previous state.  
- **Application Procedure**:  
  1. Identify the cell with glyph `g1`.  
  2. Toggle its value (0 ↔ 1).  
  3. No neighboring cells are affected (as per trajectory steps).  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` toggles its value (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 3**: Clicking `C` (g2) toggles it from 0 → 1.  
  - **Other Observations**: No g2 clicks in the trajectory show other effects.  
- **Application Procedure**:  
  1. Identify the cell with glyph `g2`.  
  2. Toggle its value (0 ↔ 1).  
  3. No neighboring cells are affected (as per trajectory steps).  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` toggles its value (0 → 1 or 1 → 0).  
- **Supporting Evidence**:  
  - **Step 1**: Clicking `H` (g3) toggles it from 1 → 0.  
  - **Step 2**: Clicking `A` (g3) toggles it from 1 → 0.  
  - **Observation**: All g3 clicks (e.g., `H`, `A`) flip the cell's value, regardless of its previous state.  
- **Application Procedure**:  
  1. Identify the cell with glyph `g3`.  
  2. Toggle its value (0 ↔ 1).  
  3. No neighboring cells are affected (as per trajectory steps).  

---

### **Unresolved Cases**
- **Neighboring Cells**: The trajectory does not show any changes to neighboring cells when a glyph is clicked. This suggests that the rules may not involve adjacent cells, or the given steps are not sufficient to infer such behavior.  
- **Boundary Effects**: The rules do not specify how glyphs at the board edges (e.g., `A`, `I`, `G`, `H`) interact with boundaries. The trajectory steps do not include clicks on edge cells that would trigger boundary-specific behavior.  

### **Application Example**
**New Board**:  
Initial state: `A=0, B=1, C=0, D=1, E=0, F=0, G=1, H=0, I=1`  
**Click**: `E` (glyph `g1`)  
**Result**: `E` toggles from 0 → 1 → Final state: `A=0, B=1, C=0, D=1, E=1, F=0, G=1, H=0, I=1`  

**Explanation**: The rule for `g1` toggles the clicked cell, resulting in `E=1`. No other cells are altered.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Glyph g1:**  
- **Rule:** When a cell with glyph `g1` is clicked and its value is **0**, it flips to **1**, and the cell directly below it (same column, row+1) also flips to **1**.  
- **Evidence:** In the fourth step of the trajectory, clicking cell **B** (g1, value 0) resulted in **B** flipping to **1** and **E** (directly below B) flipping from **0** to **1**.  
- **Application:** If a `g1` cell is **0**, clicking it toggles it to **1** and affects the cell below. If the cell is **1**, the rule is untested and cannot be confirmed.  

**Glyph g2:**  
- **Rule:** Clicking a `g2` cell toggles its value (0 → 1, 1 → 0). No neighboring cells are affected.  
- **Evidence:**  
  - First step: Clicking **D** (g2, value 1) flipped it to **0**.  
  - Third step: Clicking **D** (g2, value 0) flipped it to **1**.  
  - Neighboring cells (**A**, **E**, **G**) remained unchanged in both cases.  
- **Application:** Clicking a `g2` cell always toggles its value. Neighbors are unaffected regardless of the cell’s original state.  

**Glyph g3:**  
- **Rule:** Clicking a `g3` cell with value **0** flips it to **1**. No neighboring cells are affected.  
- **Evidence:** In the second step, clicking **A** (g3, value 0) flipped it to **1**. Neighboring cells (**B**, **D**) remained unchanged.  
- **Application:** If a `g3` cell is **0**, clicking it toggles it to **1**. If the cell is **1**, the rule is untested and cannot be confirmed.  

**Unresolved Cases:**  
- **g1 and g3** behaviors when the cell is **1** are not observed in the trajectory.  
- **g1** may flip the cell below if the cell is **1**, but this is untested.  
- **g3** may flip the cell to **0** if it is **1**, but this is untested.  

**Boundary Conditions:**  
- For `g2`, clicking a cell at the edge (e.g., **A** or **G**) only toggles the cell itself, as no neighbors exist.  
- For `g1` and `g3`, clicking a cell at the bottom row (e.g., **I** or **H**) does not affect a cell below (since it is out of bounds).  

This skill is grounded in the observed transitions from the trajectory. Rules for `g2` are fully supported, while `g1` and `g3` require further evidence to confirm all cases.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill Output

#### **Glyph g1 Rules**
- **When clicked on a 0**:  
  - Toggle the clicked cell to 1.  
  - Toggle the cell to the **right** (if exists).  
  - Toggle the cell to the **below** (if exists).  
- **When clicked on a 1**:  
  - Toggle the clicked cell to 0.  
- **Evidence**:  
  - Clicking **E (g1, 0)** in step 3 toggled **E→1**, **F→0**, and **H→1**.  
  - Clicking **I (g1, 0)** in step 4 toggled **I→1** (no adjacent cells to affect).  
  - Clicking **B (g1, 1)** in step 6 toggled **B→0**.  

#### **Glyph g2 Rules**
- **When clicked on a 1**:  
  - Toggle the clicked cell to 0.  
- **When clicked on a 0**:  
  - Toggle the clicked cell to 1.  
- **Evidence**:  
  - Clicking **D (g2, 1)** in step 1 toggled **D→0**.  
  - Clicking **G (g2, 0)** in step 7 (unobserved in trajectory) would toggle **G→1**.  

#### **Glyph g3 Rules**
- **When clicked on a 1**:  
  - Toggle the clicked cell to 0.  
- **When clicked on a 0**:  
  - Toggle the clicked cell to 1.  
- **Evidence**:  
  - Clicking **F (g3, 1)** in step 2 toggled **F→0**.  
  - Clicking **H (g3, 1)** in step 5 toggled **H→0**.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** (0 or 1) before the click.  
3. **Apply the rule**:  
   - For **g1**:  
     - If the cell is **0**, toggle it and its **right** and **below** neighbors (if they exist).  
     - If the cell is **1**, toggle it to **0**.  
   - For **g2** and **g3**:  
     - If the cell is **1**, toggle it to **0**.  
     - If the cell is **0**, toggle it to **1**.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries**: Do not affect cells outside the 3x3 grid.  

---

### **Unresolved Cases**
- **g2 and g3 on 0**: No observed examples of g2 or g3 being clicked on 0 in the trajectory. The rules are inferred based on the behavior of g1 and the assumption that glyphs share consistent rules.  
- **g1 on 1**: Only one observed example (B, step 6), but the rule is inferred to be a toggle to 0.  

This skill is grounded in the observed transitions and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g3**  
**Rule:** Clicking a cell with glyph `g3` toggles its value:  
- If the cell is `0` before the click, it becomes `1`.  
- If the cell is `1` before the click, it becomes `0`.  

**Supporting Evidence:**  
- **Step 1:** Clicking `F` (g3, 1) → `F` becomes `0` (toggled).  
- **Step 2:** Clicking `A` (g3, 0) → `A` becomes `1` (toggled).  
- **Step 3:** Clicking `A` again (g3, 1) → `A` becomes `0` (toggled).  

**Applicability:**  
- This rule applies to all cells with glyph `g3`, regardless of their position (e.g., edge or center cells).  
- **Boundary Behavior:** Clicking a cell at the edge (e.g., `A`) toggles only the clicked cell, as no neighboring cells are affected in the observed trajectory.  

---

#### **Glyph g2**  
**Rule:** Clicking a cell with glyph `g2` changes it from `1` to `0`.  
- If the cell is `0` before the click, the rule is **untested** (no evidence in the trajectory).  
- The rule applies **only to cells with glyph `g2`**.  

**Supporting Evidence:**  
- **Step 3:** Clicking `C` (g2, 1) → `C` becomes `0` (changes from `1` to `0`).  

**Applicability:**  
- This rule applies to all cells with glyph `g2`.  
- **Boundary Behavior:** Clicking a cell at the edge (e.g., `C` in the middle row) changes only the clicked cell, as no neighboring cells are affected in the observed trajectory.  

---

#### **Glyph g1**  
**Rule:** **Unconfirmed**.  
- No observed clicks on `g1` in the trajectory.  
- **Possibility 1:** Clicking a `g1` cell toggles its value (0 ↔ 1).  
- **Possibility 2:** Clicking a `g1` cell changes it to `0` if it is `1`, or leaves it unchanged if it is `0`.  

**Supporting Evidence:**  
- No transitions involving `g1` in the trajectory.  
- **Unresolved Cases:**  
  - The rule for `g1` cannot be determined from the given data.  
  - A single example (e.g., clicking a `g1` cell) is insufficient to confirm or refute the rule.  

---

### Application Procedure  
1. **For g3:**  
   - Click a cell with glyph `g3`.  
   - If the cell is `0`, it becomes `1`.  
   - If the cell is `1`, it becomes `0`.  
   - **Boundary cells** (e.g., `A`, `H`, `I`) toggle only the clicked cell.  

2. **For g2:**  
   - Click a cell with glyph `g2`.  
   - If the cell is `1`, it becomes `0`.  
   - If the cell is `0`, the rule is **untested**.  

3. **For g1:**  
   - **Untested.** No evidence in the trajectory.  
   - **Assumption:** If a `g1` cell is clicked, it may toggle or reset to `0`, but this is **not confirmed**.  

---

### Unresolved Cases  
- **Glyph g1:** No observed transitions. The rule remains **uncertain**.  
- **Glyph g2:** The rule applies only to `1` → `0` transitions. No evidence for `0` → `1` behavior.  
- **Boundary Effects:** The trajectory does not confirm whether glyph rules interact with board edges (e.g., `A`, `H`, `I`).  

This skill is grounded in the observed trajectory but acknowledges uncertainties for untested glyphs and edge cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** toggles its state (0 ↔ 1).  
- **Conditions**:  
  - If the clicked cell is **0**, it becomes **1**.  
  - If the clicked cell is **1**, it becomes **0**.  
- **Supporting Evidence**:  
  - **Step 1**: Clicking I (g1, state 1 → 0).  
  - **Step 3**: Clicking I (g1, state 0 → 1).  
  - **Step 6**: Clicking E (g1, state 0 → 1).  
  - **Step 8**: Clicking E (g1, state 1 → 0).  
- **Unconfirmed Possibility**:  
  - No evidence of neighboring cells being affected. The rule applies only to the clicked cell.  

---

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** toggles its state (0 ↔ 1).  
- **Conditions**:  
  - If the clicked cell is **0**, it becomes **1**.  
  - If the clicked cell is **1**, it becomes **0**.  
- **Supporting Evidence**:  
  - **Step 4**: Clicking G (g2, state 0 → 1).  
  - **Step 7**: Clicking C (g2, state 1 → 0).  
- **Unconfirmed Possibility**:  
  - No evidence of neighboring cells being affected. The rule applies only to the clicked cell.  

---

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** toggles its state (0 ↔ 1).  
- **Conditions**:  
  - If the clicked cell is **0**, it becomes **1**.  
  - If the clicked cell is **1**, it becomes **0**.  
- **Supporting Evidence**:  
  - **Step 2**: Clicking H (g3, state 0 → 1).  
  - **Step 5**: Clicking A (g3, state 0 → 1).  
- **Unconfirmed Possibility**:  
  - No evidence of neighboring cells being affected. The rule applies only to the clicked cell.  

---

### **Application Procedure**
1. **For any glyph (g1, g2, g3)**:  
   - Check the state (0 or 1) of the clicked cell **before** the click.  
   - Toggle the clicked cell's state (0 ↔ 1).  
   - **No changes to neighboring cells** are observed in the provided trajectory.  

2. **Boundary Clipping**:  
   - Cells on the edge of the board (e.g., A, I, G, H) do not have neighboring cells in all directions. Only the clicked cell is toggled.  

3. **Goal Matching**:  
   - The terminal reward is **1** if the final state matches the goal (e.g., "100101111").  
   - The rules apply independently of the goal or remaining clicks.  

---

### **Unresolved Cases**
- **Neighboring Cell Effects**:  
  - The problem states that for the same glyph, clicking a 0 or 1 can affect neighboring cells differently. However, **no evidence** in the provided trajectory shows such effects. The observed transitions only involve toggling the clicked cell.  
  - **Alternative Explanation**: The rules may involve neighboring cells in other scenarios not captured in this trajectory.  

- **Glyph-Specific Patterns**:  
  - No distinct patterns (e.g., g1 toggles left, g2 toggles up/down, g3 toggles right) are confirmed. The current rules apply uniformly to all glyphs.  

---

### **Final Note**
The trajectory provides sufficient evidence to infer that each glyph toggles its own state, regardless of its glyph type or the state of the clicked cell. The problem's mention of neighboring cells remains unverified and is not supported by the observed transitions.
</trajectory_skill>