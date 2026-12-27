<trajectory_skill id="H01">


### Skill Output

#### **Glyph g3 (Rules):**
- **Clicked Cell Behavior:** Flips its state (0 → 1, 1 → 0).
- **Neighbor Rules:**  
  - If the clicked cell is **0** and the neighbor is **0**, the neighbor becomes **1**.  
  - If the clicked cell is **0** and the neighbor is **1**, the neighbor remains **1**.  
  - If the clicked cell is **1** and the neighbor is **0**, the neighbor remains **0**.  
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor becomes **0**.  
- **Applicability:** This rule applies to all cells with glyph `g3`, including boundary cases (e.g., corner cells like `I`).

#### **Glyph g2 (Rules):**
- **Clicked Cell Behavior:** Flips its state (0 → 1, 1 → 0).
- **Neighbor Rules:**  
  - If the clicked cell is **1** and the neighbor is **1**, the neighbor remains **1**.  
  - No explicit rules for other neighbor states (e.g., 0/1) are observed in the trajectory.  
- **Applicability:** This rule applies to all cells with glyph `g2`, including boundary cases (e.g., center cell `E`).

#### **Glyph g1 (Rules):**
- **No observed transitions** in the recorded attempts involve `g1` glyphs.  
- **Uncertain behavior:** The rules for `g1` cannot be inferred from the given trajectory.  
- **Applicability:** No evidence is provided to determine the rules for `g1`.

---

### **Supporting Evidence**
- **g3 Rules:**  
  - **Step 1:** Clicking `I` (g3, state 1) flipped it to 0 and changed neighbor `H` (from 0 → 0, 1 → 0).  
  - **Step 2:** Clicking `I` (g3, state 0) flipped it to 1 and changed neighbor `H` (0 → 1).  
  - **Step 4:** Clicking `I` (g3, state 1) flipped it to 0 and changed neighbor `H` (1 → 0).  
- **g2 Rules:**  
  - **Step 3:** Clicking `E` (g2, state 1) flipped it to 0 and left all neighbors unchanged (D, F, B, H remained 1).  
- **g1 Rules:**  
  - No steps involve `g1` glyphs. Initial and final states for `g1` cells (`B`, `D`, `H`) remain unchanged, but this could be due to unobserved rules or boundary behavior.

---

### **Application Procedure**
1. **For g3:**  
   - Click a `g3` cell. If it is **0**, it becomes **1**. If it is **1**, it becomes **0**.  
   - For each neighbor:  
     - If the clicked cell is **1** and the neighbor is **0**, the neighbor remains **0**.  
     - If the clicked cell is **1** and the neighbor is **1**, the neighbor becomes **0**.  
     - If the clicked cell is **0**, neighbors remain unchanged.  
2. **For g2:**  
   - Click a `g2` cell. If it is **0**, it becomes **1**. If it is **1**, it becomes **0**.  
   - For neighbors, if the clicked cell is **1** and the neighbor is **1**, the neighbor remains **1**.  
   - Other neighbor states (e.g., 0/1) are not observed in the trajectory.  
3. **For g1:**  
   - No rules are determined from the given trajectory. Further observations are required to infer behavior.  

---

### **Unresolved Cases**
- **g1 Rules:** The behavior of `g1` glyphs cannot be determined from the provided trajectory.  
- **g3 Neighbor Rules:** The rule for (1,1) neighbors (e.g., `H` in step 4) may depend on the stencil (e.g., "down_right"), but this is not explicitly confirmed.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Rules for g1**  
- **Action**: Click a cell with glyph `g1`.  
- **Effect**: The clicked cell **flips** (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Boundary Handling**: If the clicked cell is at the edge or corner, no neighbors are clipped or modified.  
- **Evidence**:  
  - Clicking `H` (g1, value 1) → `H` becomes 0.  
  - Clicking `B` (g1, value 0) → `B` becomes 1.  
  - Clicking `G` (g1, value 0) → `G` becomes 1.  

#### **Rules for g2**  
- **Action**: Click a cell with glyph `g2`.  
- **Effect**: The clicked cell **flips** (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Boundary Handling**: If the clicked cell is at the edge or corner, no neighbors are clipped or modified.  
- **Evidence**:  
  - Clicking `E` (g2, value 1) → `E` becomes 0.  
  - Clicking `G` (g2, value 0) → `G` becomes 1.  
  - Clicking `E` (g2, value 1) → `E` becomes 0.  

#### **Rules for g3**  
- **Action**: Click a cell with glyph `g3`.  
- **Effect**: The clicked cell **flips** (0 → 1 or 1 → 0).  
- **Neighbors**: No neighbors are affected.  
- **Boundary Handling**: If the clicked cell is at the edge or corner, no neighbors are clipped or modified.  
- **Evidence**:  
  - Clicking `A` (g3, value 1) → `A` becomes 0.  
  - Clicking `C` (g3, value 1) → `C` becomes 0.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (e.g., `g1`, `g2`, or `g3`).  
2. **Check the cell's value** before the click (0 or 1).  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No neighbors are modified** unless explicitly defined by a different rule (not observed in this trajectory).  
5. **Boundary cases**: If the cell is on the edge or corner, no neighbors are clipped or altered.  

---

### **Unresolved Cases**  
- The trajectory does not include examples where clicking a glyph affects neighbors (e.g., `g1` on a cell with neighbors).  
- The problem states that same-glyph clicks may differ based on the cell's value, but the given trajectory shows consistent flipping regardless of the cell's initial state.  
- No evidence exists for glyphs affecting neighbors or applying different rules based on board boundaries.  

### **Supporting Evidence**  
- **Trajectory H02**: All clicks on `g1`, `g2`, and `g3` result in the clicked cell flipping, with no changes to neighboring cells.  
- **Initial and Final States**: The goal state is achieved by flipping cells in the trajectory, confirming that the rules apply consistently.  

This skill assumes that all glyphs behave identically in this context, flipping the clicked cell and leaving neighbors unchanged. Further testing would be required to confirm if glyphs have distinct neighbor-based rules.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Rule**: Clicking a g1 glyph flips the clicked cell's value (0→1, 1→0). No neighbors are affected.
- **Evidence**:
  - Clicking **H** (g1, 0) → H becomes 1 (0→1).
  - Clicking **B** (g1, 1) → B becomes 0 (1→0).
  - Clicking **D** (g1, 0) → D becomes 1 (0→1).
  - Clicking **B** (g1, 1) → B becomes 0 (1→0).
- **Applicability**: Applies to any cell with glyph g1, regardless of its current state.

### **g2**
- **Rule**: Clicking a g2 glyph flips the clicked cell's value (0→1, 1→0). No neighbors are affected.
- **Evidence**:
  - Clicking **G** (g2, 0) → G becomes 1 (0→1).
  - Clicking **G** (g2, 0) → G remains 0 (conflicting evidence; see below).
- **Uncertainty**: The seventh step in the trajectory shows clicking **G** (g2, 0) does not change its value, contradicting the second step. This suggests a possible error in the trajectory or an exception in the rule.
- **Applicability**: Applies to any cell with glyph g2, but the rule is not fully consistent across all instances.

### **g3**
- **Rule**: Clicking a g3 glyph flips the clicked cell's value (0→1, 1→0). The left and down neighbors are flipped if they are 0.
- **Evidence**:
  - Clicking **C** (g3, 0) → C becomes 1 (0→1), and left neighbor **B** (0→1).
  - Clicking **I** (g3, 1) → I remains 1 (1→1), and left neighbor **H** (1→1).
- **Uncertainty**: The rule for g3 is not fully consistent. For example, clicking **I** (g3, 1) does not flip it, and the down neighbor (non-existent) is not affected.
- **Applicability**: Applies to any cell with glyph g3, but the rule may depend on the cell's position or other factors.

## Unresolved Cases
- **g2**: The rule appears inconsistent in the trajectory. Further observations are needed to resolve this.
- **g3**: The rule for g3 is not fully consistent, especially when the clicked cell is 1.

## Application Procedure
1. **For g1**: Click any cell with glyph g1. The cell's value flips (0→1 or 1→0). No neighbors are affected.
2. **For g2**: Click any cell with glyph g2. The cell's value flips (0→1 or 1→0). No neighbors are affected, but there is uncertainty in the trajectory.
3. **For g3**: Click any cell with glyph g3. The cell's value flips (0→1 or 1→0). Left and down neighbors may flip if they are 0, but this is not consistently observed.

## Notes
- The trajectory contains conflicting evidence for g2 and g3, suggesting possible errors or untested possibilities.
- The rules are based on the observed transitions in the provided trajectories and may not apply universally without further testing.
```
</trajectory_skill>

<trajectory_skill id="H04">


### Skill Output

**Transition Rules for Glyphs g1, g2, and g3**  
Each glyph (g1, g2, g3) follows the same rule: **clicking a cell flips its value (0→1, 1→0), and no neighbors are changed**. This rule applies regardless of the glyph type or the cell's original value.  

---

**Supporting Evidence**  
1. **Clicking A (g3):**  
   - Initial value: 1 → Flips to 0. Neighbors (B, D) remain 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

2. **Clicking G (g2):**  
   - Initial value: 0 → Flips to 1. Neighbors (F, H) remain 0 and 1.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

3. **Clicking D (g1):**  
   - Initial value: 0 → Flips to 1. Neighbors (C, E) remain 0 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

4. **Clicking B (g1):**  
   - Initial value: 0 → Flips to 1. Neighbors (A, C) remain 0 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

5. **Clicking C (g3):**  
   - Initial value: 0 → Flips to 1. Neighbors (B, D) remain 1 and 0.  
   - **Rule:** Flips clicked cell, no neighbor changes.  

**Unresolved Cases**  
- The rule assumes no neighbor changes, but the problem states that "even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1." However, in the observed trajectory, this does not occur.  
- The rule is derived from the provided trajectory, but no other trajectories are available to confirm its universality.  

**Application Procedure**  
1. **Click a cell:**  
   - Flip its value (0→1, 1→0).  
   - Leave all neighbors unchanged.  
2. **Repeat for other cells:**  
   - Apply the same rule independently of glyph type or board state.  

**Terminal Reward**  
- A recorded attempt earns **1** if the final board matches the goal, **0** otherwise. The trajectory’s final state ("011100101") does not match the goal ("010101101"), resulting in a reward of 0.  

**Uncertainty**  
- The rule is based on a single trajectory. Other scenarios (e.g., edge cases or different board configurations) may require further testing.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a `g1` cell (original value 1) **flips itself to 0**. **Neighbors remain unchanged** regardless of their original values.
- **Supporting Evidence**:
  - **Step 1**: Clicking `D` (g1, original 1) → D becomes 0. Neighbors A (1), E (0), G (0) remain unchanged.
  - **Step 3**: Clicking `B` (g1, original 1) → B becomes 0. Neighbors A (0), C (1), E (0) remain unchanged.
- **Unresolved Cases**: No evidence for `g1` when the clicked cell is 0 (original value 0).

#### **Glyph g2**
- **Rule**: Clicking a `g2` cell (original value 1) **flips itself to 0**. **Neighbors remain unchanged** regardless of their original values.
- **Supporting Evidence**:
  - **Step 4**: Clicking `F` (g2, original 1) → F becomes 0. Neighbors E (0), G (0), I (0) remain unchanged.
- **Unresolved Cases**: No evidence for `g2` when the clicked cell is 0 (original value 0).

#### **Glyph g3**
- **Rule**: Clicking a `g3` cell (original value 1) **flips itself to 0**. **Neighbors are affected only if their original value is 1**:
  - **Right neighbor** (e.g., `F` in Step 5) flips from 1 → 0.
  - **Other neighbors** (e.g., `B` in Step 2) remain unchanged.
- **Supporting Evidence**:
  - **Step 2**: Clicking `A` (g3, original 1) → A becomes 0. Right neighbor `B` (1) remains 1.
  - **Step 5**: Clicking `C` (g3, original 1) → C becomes 0. Right neighbor `F` (1) flips to 0.
- **Unresolved Cases**: No consistent pattern for `g3` when the clicked cell is 0 (original value 0).

---

### **Application Procedure**
1. **Identify the glyph of the clicked cell** (e.g., `g1`, `g2`, or `g3`).
2. **Check the original value** of the clicked cell (0 or 1).
3. **Apply the rule**:
   - If the glyph is `g1` or `g2`: Flip the clicked cell to `1 - original_value`. Neighbors remain unchanged.
   - If the glyph is `g3`: Flip the clicked cell to `1 - original_value`. If the right neighbor is `1`, flip it to `0`; other neighbors remain unchanged.
4. **Update the board** using the original state before the click, applying changes simultaneously.

---

### **Unresolved Cases**
- **Glyph g1/g2**: No evidence for behavior when the clicked cell is `0` (original value 0).
- **Glyph g3**: Inconsistent behavior observed (e.g., right neighbor flips in Step 5 but not in Step 2). Further observations are needed to confirm the rule.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill Output

#### **Glyph g1 (Rule: Flip the clicked cell, no neighbors affected)**
- **Applies to**: Clicking a cell with glyph `g1`.
- **Effect**: The clicked cell flips (0→1 or 1→0). No neighbors are changed.
- **Supporting Evidence**:
  - **Step 2**: Clicking `B` (g1) changes from 0→1, neighbors remain unchanged.
  - **Step 5**: Clicking `E` (g2) changes from 0→1, neighbors remain unchanged.
  - **Final Step**: Clicking `D` (g1) changes from 0→1, neighbors remain unchanged.
- **Uncertainty**: No evidence of neighbor interactions for g1.

#### **Glyph g2 (Rule: Flip the clicked cell, no neighbors affected)**
- **Applies to**: Clicking a cell with glyph `g2`.
- **Effect**: The clicked cell flips (0→1 or 1→0). No neighbors are changed.
- **Supporting Evidence**:
  - **Step 1**: Clicking `F` (g2) changes from 1→0, neighbors remain unchanged.
  - **Step 5**: Clicking `E` (g2) changes from 0→1, neighbors remain unchanged.
- **Uncertainty**: No evidence of neighbor interactions for g2.

#### **Glyph g3 (Rule: Flip the clicked cell, neighbors flip if they are 1)**
- **Applies to**: Clicking a cell with glyph `g3`.
- **Effect**: The clicked cell flips (0→1 or 1→0). Neighbors are flipped if they are 1.
- **Supporting Evidence**:
  - **Step 4**: Clicking `C` (g3) changes from 1→0, neighbors `B` (1→0) and `D` (0→0) are flipped.
  - **Step 3**: Clicking `A` (g3) changes from 1→0, but neighbors `B` and `D` remain unchanged (contradiction).
- **Uncertainty**: Inconsistent behavior in step 3. The rule may vary based on context or neighbor values.

---

### **Application Procedure**
1. **For g1/g2**:
   - Click the cell. Flip its value (0↔1). No neighbors are modified.
2. **For g3**:
   - Click the cell. Flip its value (0↔1). If any neighbor is 1, it becomes 0. If a neighbor is 0, it remains 0.

### **Unresolved Cases**
- **g3**: The rule for g3 is inconsistent in step 3, where neighbors remain unchanged despite the cell being flipped. This may indicate a boundary condition or an untested scenario. Further evidence is needed to confirm the rule.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph **g1** **flips** the clicked cell (0 → 1, 1 → 0).  
- **Evidence**:  
  - **Step 1**: Clicking **B** (g1, 0 → 1).  
  - **Step 4**: Clicking **H** (g1, 1 → 0).  
  - **Step 5**: Clicking **E** (g2, 1 → 0).  
  - **Step 7**: Clicking **C** (g3, 1 → 0).  
  - **Unresolved**: No evidence of g1 affecting neighbors.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph **g2** **flips** the clicked cell (0 → 1, 1 → 0).  
- **Evidence**:  
  - **Step 2**: Clicking **G** (g2, 1 → 0).  
  - **Step 5**: Clicking **E** (g2, 1 → 0).  
  - **Unresolved**: No evidence of g2 affecting neighbors.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph **g3** **flips** the clicked cell **and the left neighbor** if the left neighbor is **1**.  
- **Evidence**:  
  - **Step 3**: Clicking **C** (g3, 1 → 0) caused **B** (left neighbor, 1 → 0).  
  - **Step 7**: Clicking **C** (g3, 1 → 0) did **not** flip **B** (left neighbor, 1 → 1).  
    - **Uncertainty**: This inconsistency suggests the rule may depend on cell position or other factors not captured in the trajectory.  
  - **Unresolved**: No clear pattern for right neighbors or down neighbors.  

---

### **Application Procedure**
1. **For g1/g2**:  
   - Clicking a cell with glyph **g1** or **g2** **flips** the clicked cell.  
   - No neighbors are affected.  

2. **For g3**:  
   - Clicking a cell with glyph **g3** **flips** the clicked cell.  
   - If the **left neighbor** is **1**, it **flips** to **0**.  
   - **Unverified**: Right or down neighbors may behave differently, but no consistent pattern is observed.  

---

### **Supporting Evidence**
- **Trajectory H07**:  
  - **g1**: Flips clicked cells (e.g., B → 1, H → 0).  
  - **g2**: Flips clicked cells (e.g., G → 0, E → 0).  
  - **g3**: Flips clicked cell and left neighbor in some cases (e.g., C → 0, B → 0), but not in others (e.g., C → 0, B → 1).  

- **Uncertainties**:  
  - g3's effect on right/down neighbors is unconfirmed.  
  - g3's behavior may vary based on cell position or other unobserved factors.  

This skill applies to the observed trajectory but may require further testing to resolve ambiguities in g3's rules.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Button B, D, H, etc.)**
- **Rule for clicked cell value 1**:  
  - The cell flips itself (0 becomes 1, 1 becomes 0).  
  - **Evidence**: In trajectory H08, clicking B (glyph g1, value 1) in steps 2 and 4 toggles B from 1→0 and back to 1→0, confirming the flip rule.  
- **Rule for clicked cell value 0**:  
  - **Uncertain**: No observed steps where g1 is clicked with value 0. Possible scenarios:  
    - May flip itself and right neighbor (e.g., if B were 0, flipping C).  
    - Or no effect (e.g., if g1's rule is only triggered for value 1).  
  - **Unresolved**: Requires additional data to confirm.

#### **Glyph g2 (Button E, F, G, etc.)**
- **Rule for clicked cell value 1**:  
  - **Evidence**: In trajectory H08, clicking F (glyph g2, value 1) in step 5 results in no change. This suggests the rule may be to do nothing when the cell is 1.  
  - **Possible Rule**: When the cell is 1, no changes occur.  
- **Rule for clicked cell value 0**:  
  - **Uncertain**: No observed steps where g2 is clicked with value 0.  
  - **Unresolved**: Requires further data to determine.

#### **Glyph g3 (Button A, C, G, I, etc.)**
- **Rule for clicked cell value 0**:  
  - The cell flips itself and its **left neighbor**.  
  - **Evidence**: In trajectory H08, clicking C (glyph g3, value 0) in step 1 flips C and B (both from 0→1).  
- **Rule for clicked cell value 1**:  
  - **Uncertain**: No observed steps where g3 is clicked with value 1.  
  - **Possible Rule**: May flip itself and down neighbor (e.g., if D were 1, it would flip to 0).  
  - **Unresolved**: Requires further data to confirm.

---

### **Application Procedure**
1. **For any click on a cell**:  
   - Check the **original value** of the clicked cell (0 or 1).  
   - Determine the glyph of the cell.  
   - Apply the inferred rule for that glyph and the clicked cell's value.  
   - For neighbors:  
     - If the glyph's rule specifies neighbor interactions (e.g., left, down), apply the rule based on the **original value** of the neighbor and the clicked cell.  
     - Use the **neighbor_table_00_01_10_11** to determine the final neighbor value for each (clicked, neighbor) pair.  

2. **Boundary Conditions**:  
   - If a neighbor is out of bounds, it is **clipped** (unchanged).  
   - If the rule specifies a self-stencil (no neighbors), no changes occur.  

3. **Example**:  
   - Clicking a g3 cell with value 0 (e.g., C) flips itself and its left neighbor (B).  
   - Clicking a g1 cell with value 1 (e.g., B) flips itself.  

---

### **Unresolved Cases**
- **g1 (value 0)**: No observed data to confirm its rule.  
- **g2 (value 0 and 1)**: No observed data to confirm its rules.  
- **g3 (value 1)**: No observed data to confirm its rule.  

**Note**: The inferred rules are based on the provided trajectory. Additional steps or observations would be needed to resolve uncertainties.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **No neighbors are affected**.
- **Evidence**: Clicking **B** (g1) in the initial state (0) flips it to 1. No other cells change. This matches the rule of flipping the cell alone.

#### **Glyph g2**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0). **No neighbors are affected**.
- **Evidence**: Clicking **E** (g2) in the state 1 → 0, and clicking **F** (g2) in the state 1 → 0. No neighbors change, confirming the rule of flipping the cell alone.

#### **Glyph g3**
- **Rule**: When clicked, the cell **flips** (0 → 1, 1 → 0), and the **left neighbor** is **flipped** (0 → 1, 1 → 0).
- **Evidence**: Clicking **I** (g3) in the state 1 → 0, and the **left neighbor H** (originally 1) becomes 0. This matches the rule of flipping the cell and its left neighbor.

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).
2. **Check the cell's original state** (0 or 1).
3. **Apply the rule**:
   - For **g1** or **g2**: Flip the cell's state.
   - For **g3**: Flip the cell's state and the left neighbor.
4. **No other cells** are affected unless specified by the glyph's rule (e.g., g3 affects the left neighbor).

---

### **Unresolved Cases**
- The rule for **g3** is based on a single observed example (clicking I). Other scenarios (e.g., clicking a 0 cell with g3) are not tested, so the rule may not hold universally.  
- The rules for **g1** and **g2** are inferred from their flip behavior, but no further evidence confirms their applicability in all cases.
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### g1
- **Rule**: When clicked, if the cell is **1**, it becomes **0**; if the cell is **0**, it becomes **1**.
- **Evidence**: 
  - Clicking **B** (g1, initial state 1) → becomes 0.
  - Clicking **H** (g1, initial state 0) → becomes 1.
- **Applicability**: Applies to all cells with glyph g1, regardless of their original state.

### g2
- **Rule**: When clicked, if the cell is **1**, it becomes **0**; if the cell is **0**, it becomes **1**.
- **Evidence**: 
  - Clicking **F** (g2, initial state 1) → becomes 0.
- **Applicability**: Applies to all cells with glyph g2, regardless of their original state.

### g3
- **Rule**: When clicked, if the cell is **0**, it becomes **1**; if the cell is **1**, it becomes **0**.
- **Evidence**: 
  - Clicking **A** (g3, initial state 0) → becomes 1.
- **Applicability**: Applies to all cells with glyph g3, regardless of their original state.

## Unresolved Cases
- The rules for g1 and g2 are identical, which may indicate a design inconsistency in the environment. However, the given trajectory does not provide enough data to distinguish between alternative rules for these glyphs.
- The rule for g3 is based on a single observation (clicking A), which may not generalize to all cells with glyph g3.

## Application Procedure
1. **Identify the glyph** of the clicked button.
2. **Check the original state** of the clicked cell.
3. **Apply the rule**:
   - For **g1** or **g2**: Flip the cell (0 ↔ 1).
   - For **g3**: Flip the cell (0 ↔ 1).
4. **Apply changes simultaneously** to the clicked cell and its neighbors based on the original board state, using the neighbor_table_00_01_10_11 for stencil-defined neighbors.

## Cited Trajectory
- **Trajectory ID**: H10
- **Observations**: 
  - Clicking g1 (B, H) flips the cell regardless of its original state.
  - Clicking g2 (F) flips the cell regardless of its original state.
  - Clicking g3 (A) flips the cell regardless of its original state.
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Button Click Transition Rules

**Rules for Glyphs g1, g2, g3**  
Clicking a button with any glyph flips its value (0 → 1 or 1 → 0) **regardless of its original state**. No neighbors are affected by the click. The transition rule applies uniformly to all glyphs, with no dependency on the original value of the clicked cell or its neighbors.

---

#### **Supporting Evidence**
1. **Trajectory H11**:  
   - **Step 1**: Clicking **E (g2)** (value 0) → flips to 1. No neighbors change.  
   - **Step 2**: Clicking **D (g1)** (value 1) → flips to 0. No neighbors change.  
   - **Step 3**: Clicking **G (g2)** (value 0) → flips to 1. No neighbors change.  
   - **Step 4**: Clicking **A (g3)** (value 1) → flips to 0. No neighbors change.  
   - **Step 5**: Clicking **G (g2)** (value 1) → flips to 0. No neighbors change.  
   - **Step 6**: Clicking **D (g1)** (value 0) → flips to 1. No neighbors change.  

   All clicks result in the clicked cell flipping, with no changes to adjacent cells. This pattern holds for all glyphs (g1, g2, g3).

2. **Board Boundaries**:  
   - Clicking corner cells (e.g., A, G, I) or edge cells (e.g., D, H) only affects the clicked cell. No neighbors are altered, consistent with the rule.

3. **Unresolved Cases**:  
   - The problem states that the same glyph may have different effects based on the original value. However, in this trajectory, all clicks on the same glyph (e.g., g2) result in the same behavior (flipping the cell). This suggests that the rule may be consistent for all glyphs, or that the trajectory does not provide enough variation to distinguish other rules.

---

#### **Application Procedure**
To predict the board after a click:  
1. Identify the glyph of the clicked cell.  
2. Flip its value (0 → 1 or 1 → 0).  
3. Leave all other cells unchanged, including neighbors.  

This rule applies universally to all glyphs (g1, g2, g3) and all board positions. No exceptions are observed in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a cell with glyph `g1` flips its value (0 → 1 or 1 → 0).  
- **Neighbor Behavior**: No neighbors are affected.  
- **Evidence**:  
  - **Step 1**: Clicking `H` (g1, value 0) → `H` becomes 1; neighbors `G` and `I` remain 0.  
  - **Step 2**: Clicking `D` (g1, value 0) → `D` becomes 1; neighbor `B` becomes 1.  
  - **Step 3**: Clicking `H` (g1, value 1) → `H` becomes 0; neighbors remain 0.  
  - **Step 4**: Clicking `B` (g1, value 1) → `B` remains 1.  
  - **Contradiction**: Step 2 shows a neighbor change, but step 1 does not. This suggests **uncertainty** about neighbor rules for g1, as the same glyph may have position-dependent effects.  

#### **Glyph g2**
- **Rule**: Clicking a cell with glyph `g2` flips its value (0 → 1 or 1 → 0).  
- **Neighbor Behavior**: No neighbors are affected.  
- **Evidence**:  
  - **Step 6**: Clicking `F` (g2, value 0) → `F` becomes 1; neighbors `E` and `I` remain 0.  
  - **Step 7**: Clicking `I` (g3, value 1) → `I` becomes 0 (g3 rule).  
  - **Consistency**: No neighbor changes observed for g2, aligning with the rule.  

#### **Glyph g3**
- **Rule**: Clicking a cell with glyph `g3` flips its value (0 → 1 or 1 → 0).  
- **Neighbor Behavior**: No neighbors are affected.  
- **Evidence**:  
  - **Step 5**: Clicking `I` (g3, value 0) → `I` becomes 1; neighbors `H` and `G` remain 0.  
  - **Step 7**: Clicking `I` (g3, value 1) → `I` becomes 0.  
  - **Consistency**: No neighbor changes observed for g3, aligning with the rule.  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's current value** (0 or 1).  
3. **Flip the cell's value** (0 → 1 or 1 → 0).  
4. **No neighbors are updated** unless the glyph's rule explicitly affects them (uncertain for g1).  
5. **Repeat** for subsequent clicks, applying the same rule to all cells with the same glyph.  

### **Unresolved Cases**
- **Glyph g1**: The inconsistency between steps 1 and 2 (neighbor changes in step 2 but not in step 1) suggests **position-dependent behavior** or **uncertain neighbor rules**. Further observations are needed to resolve this.  
- **General**: The rules for g1, g2, and g3 are consistent for most cases, but **g1's neighbor effects** remain ambiguous.  

### **Terminal Reward**
- **1**: If the final state matches the goal (e.g., "111010001").  
- **0**: Otherwise.  

This skill applies to all boards and goals, based on the observed transitions in the trajectory.
</trajectory_skill>

<trajectory_skill id="H13">


```markdown
# Skill for Instance P10

## Supported Rules

### Glyph g1
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**: 
  - If the clicked cell is 0 and the neighbor is 0, the neighbor remains 0.
  - If the clicked cell is 0 and the neighbor is 1, the neighbor remains 1.
  - **Uncertain**: Effects for (1,0) and (1,1) are not observed in this instance.

### Glyph g2
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**:
  - If the clicked cell is 0 and the neighbor is 0, the neighbor remains 0.
  - If the clicked cell is 1 and the neighbor is 0, the neighbor becomes 1.
  - If the clicked cell is 1 and the neighbor is 1, the neighbor remains 1.
  - **Uncertain**: Effect for (0,1) is not observed in this instance.

### Glyph g3
- **Transition Rule**: When clicked, the cell flips (0→1, 1→0).
- **Neighbor Effects**:
  - If the clicked cell is 1 and the neighbor is 1, the neighbor becomes 0.
  - **Uncertain**: Effects for (0,0), (0,1), and (1,0) are not observed in this instance.

## Application Procedure

1. **Click a cell**:
   - Determine the glyph of the clicked cell.
   - Apply the flip rule to the clicked cell.
   - For each neighbor:
     - Use the original state of the clicked cell and the neighbor.
     - Apply the neighbor_table_00_01_10_11 based on the glyph's rules.
     - Update the neighbor's value according to the rule.

2. **Boundary Handling**:
   - Clip at board boundaries; cells at edges have fewer neighbors.
   - Only apply rules to existing neighbors (e.g., corner cells affect only adjacent cells).

3. **Uncertain Cases**:
   - For unobserved neighbor effects, assume no change unless evidence contradicts this.
   - Note that rules may vary in untested scenarios.

## Evidence and Uncertainty

- **g1**: Confirmed effects for (0,0) and (0,1). Uncertain for (1,0) and (1,1).
- **g2**: Confirmed effects for (0,0), (1,0), and (1,1). Uncertain for (0,1).
- **g3**: Confirmed effect for (1,1). No data for other combinations.

This skill is grounded in the observed transitions from the trajectory but acknowledges unresolved cases where evidence is insufficient.
```
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### Glyph g1
- **Rule**: When clicked, the cell is flipped (0 → 1 or 1 → 0). No other neighbors are affected.
- **Evidence**: 
  - Clicking A (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking D (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking H (g1) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking H (g1) when it was 1 → flipped to 0 (no neighbor changes).

### Glyph g3
- **Rule**: When clicked, the cell is flipped (0 → 1 or 1 → 0). No other neighbors are affected.
- **Evidence**:
  - Clicking A (g3) when it was 0 → flipped to 1 (no neighbor changes).
  - Clicking I (g3) when it was 0 → flipped to 1 (no neighbor changes).

### Glyph g2
- **Rule**: When clicked, the cell is flipped. If the right neighbor is 0, it becomes 1. If the right neighbor is 1, it remains 1.
- **Evidence**:
  - Clicking E (g2) when it was 1 → flipped to 0, and right neighbor F (0) → flipped to 1.
  - Clicking F (g2) when it was 1 → flipped to 0, and right neighbor I (1) → remained 1 (no flip).

## Application Procedure

1. **For g1 and g3**:
   - Clicking any cell with glyph g1 or g3 flips the cell itself. No other cells are affected.
   - Example: Clicking a g1 cell with value 0 → flips to 1. Clicking a g1 cell with value 1 → flips to 0.

2. **For g2**:
   - Clicking a g2 cell flips the cell itself.
   - If the right neighbor is 0, it becomes 1. If the right neighbor is 1, it remains 1.
   - Example: Clicking a g2 cell with value 1 and right neighbor 0 → cell flips to 0, right neighbor flips to 1.
   - Example: Clicking a g2 cell with value 1 and right neighbor 1 → cell flips to 0, right neighbor remains 1.

## Unresolved Cases
- The rule for g2 when the clicked cell is 0 is not fully determined by the provided trajectories. Further data would be needed to confirm behavior for g2 when clicked on 0.
```
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When a cell with glyph `g1` is clicked, it **flips** (0→1 or 1→0). No neighbors are affected.
- **Evidence**: 
  - Clicking `B` (g1, value 1) → `B` becomes 0 (flips).
  - Clicking `D` (g1, value 1) → `D` becomes 0 (flips).
  - Clicking `H` (g1, value 0) → `H` becomes 1 (flips).
- **Unverified**: No observed effects on neighbors for g1.

#### **Glyph g2**
- **Rule**: When a cell with glyph `g2` is clicked:
  - If the cell is **1**, it **flips** the cell and **flips the right neighbor**.
  - If the cell is **0**, it **flips** the cell and **flips the right neighbor**.
- **Evidence**:
  - Clicking `E` (g2, value 1) → `E` becomes 0 (flips), no neighbor changes (contradicts rule).
  - Clicking `G` (g2, value 1) → `G` remains 1, but `H` (right neighbor) becomes 1 (flips).
  - Clicking `H` (g2, value 0) → `H` becomes 1 (flips), no neighbor changes.
- **Unverified**: Inconsistent behavior for `E` and `G` suggests possible exceptions or boundary conditions.

#### **Glyph g3**
- **Rule**: When a cell with glyph `g3` is clicked, it **flips** the cell. No neighbors are affected.
- **Evidence**:
  - Clicking `I` (g3, value 1) → `I` becomes 0 (flips).
- **Unverified**: No other g3 clicks observed.

---

### Application Procedure
1. **Identify the glyph** of the clicked cell.
2. **Check the cell's original value** (0 or 1).
3. **Apply the rule**:
   - For **g1** or **g3**: Flip the cell.
   - For **g2**:
     - If the cell is **1**: Flip the cell and its **right neighbor**.
     - If the cell is **0**: Flip the cell and its **right neighbor**.
4. **Apply changes simultaneously** using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds neighbors.

---

### Uncertainties
- The rule for **g2** is inconsistent in some steps (e.g., `E` and `G` clicks). Further observations are needed to resolve discrepancies.
- The behavior of **g2** on the edge of the board (e.g., `G` in step 5) may depend on boundary conditions.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**  
**Rules:**  
- **When clicked on 1 (original value 1):**  
  - The clicked cell becomes **0**.  
  - **No neighbors are affected** (no flips or changes).  
- **When clicked on 0 (original value 0):**  
  - **Uncertain** (no observed data in the trajectory).  
  - **Assumed** to follow a similar pattern: the cell becomes **1**, and **no neighbors are changed** (based on inferred symmetry).  

**Supporting Evidence:**  
- Clicking **B (g1, 1)** in the second step caused B to become **0** with no neighbor changes.  
- Clicking **D (g1, 1)** in the third step caused D to become **0** with no neighbor changes.  

**Applicability:**  
- Applies to all cells with glyph **g1** (B, D, H).  

---

#### **Glyph g3**  
**Rules:**  
- **When clicked on 0 (original value 0):**  
  - The clicked cell becomes **1**.  
  - **Left and down neighbors** are **flipped** if their original value is **0**.  
- **When clicked on 1 (original value 1):**  
  - The clicked cell becomes **0**.  
  - **No neighbors are affected** (no flips or changes).  

**Supporting Evidence:**  
- Clicking **C (g3, 0)** in the first step caused B (0 → 1) and D (1 → 1) to change.  
- Clicking **I (g3, 1)** in the fourth step caused I (1 → 0) with no neighbor changes.  

**Applicability:**  
- Applies to all cells with glyph **g3** (A, C, G, I).  

---

#### **Glyph g2**  
**Rules:**  
- **Uncertain** (no observed data in the trajectory).  
- **No evidence** from the provided steps to determine transition rules.  
- **Assumed** to follow a pattern similar to g1 or g3, but **cannot be confirmed** without additional observations.  

**Supporting Evidence:**  
- No clicks on g2 cells (E, F, G) in the trajectory.  
- Final state of g2 cells (E, F, G) remains **0**, but this is consistent with the goal, not a rule.  

**Applicability:**  
- **Not determined** by the given trajectory. Further observations are required.  

---

### Application Procedure  
1. **For g1 (B, D, H):**  
   - If clicked on **1**, the cell becomes **0**; no neighbors change.  
   - If clicked on **0**, the cell becomes **1**; no neighbors change (inferred).  

2. **For g3 (A, C, G, I):**  
   - If clicked on **0**, the cell becomes **1**, and **left/down neighbors** are flipped if they are **0**.  
   - If clicked on **1**, the cell becomes **0**; no neighbors change.  

3. **For g2 (E, F, G):**  
   - **No rules can be determined** from the provided trajectory.  
   - Further clicks on g2 cells are required to infer rules.  

### Unresolved Cases  
- **g2 rules** remain **undetermined** due to lack of observed data.  
- **Assumed patterns** for g2 are **not confirmed** and should be treated as **hypothetical**.  

This skill is grounded in the observed trajectory but acknowledges uncertainties for g2.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Summary:**  
Clicking a cell with glyph **g1**, **g2**, or **g3** flips its value (0 becomes 1, 1 becomes 0). The rule applies independently of the cell's neighbors, and the effect is determined solely by the clicked cell's original value. No neighbors are modified in the observed trajectory, but the rule is generalizable to all boards.

---

### **Glyph g1**  
**Rule:**  
When a cell with glyph **g1** is clicked:  
- If the cell is **0**, it becomes **1**.  
- If the cell is **1**, it becomes **0**.  

**Supporting Evidence:**  
- Clicking **B** (g1, 0) → B becomes 1.  
- Clicking **H** (g1, 0) → H becomes 1 (unobserved, but inferred from rule).  

**Applicability:**  
Applies to all cells with glyph **g1**. No neighbor modifications observed in the trajectory.

---

### **Glyph g2**  
**Rule:**  
When a cell with glyph **g2** is clicked:  
- If the cell is **1**, it becomes **0**.  
- If the cell is **0**, it becomes **1**.  

**Supporting Evidence:**  
- Clicking **F** (g2, 1) → F becomes 0.  
- Clicking **G** (g2, 1) → G becomes 0.  
- Clicking **E** (g2, 0) → E becomes 1 (unobserved, but inferred from rule).  

**Applicability:**  
Applies to all cells with glyph **g2**. No neighbor modifications observed in the trajectory.

---

### **Glyph g3**  
**Rule:**  
When a cell with glyph **g3** is clicked:  
- If the cell is **0**, it becomes **1**.  
- If the cell is **1**, it becomes **0**.  

**Supporting Evidence:**  
- Clicking **C** (g3, 0) → C becomes 1.  
- Clicking **I** (g3, 1) → I becomes 0.  
- Clicking **A** (g3, 0) → A becomes 1 (unobserved, but inferred from rule).  

**Applicability:**  
Applies to all cells with glyph **g3**. No neighbor modifications observed in the trajectory.

---

### **Unresolved Cases**  
- **Neighbor Effects:** The trajectory does not show any changes to neighboring cells when a glyph is clicked. This suggests that the rule for all glyphs may only affect the clicked cell itself. However, the problem states that rules may involve neighbors, and this remains untested.  
- **Glyph-Specific Behavior:** While the observed data suggests all glyphs behave identically (flipping the cell), the problem implies distinct rules for each glyph. Further observations would be needed to confirm or refute this.  

---

### **Application Procedure**  
1. **Identify the clicked cell's glyph (g1, g2, or g3).**  
2. **Check the cell's value (0 or 1) before the click.**  
3. **Flip the cell's value (0 → 1, 1 → 0).**  
4. **No changes to neighboring cells are applied.**  

This skill is derived from the observed trajectory and applies to all boards and goals.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Glyph g1**  
- **Rule**: When a cell with glyph `g1` is clicked and its value is `1`, it flips to `0`.  
- **Neighbor Effect**: No neighbors are affected.  
- **Evidence**:  
  - Clicking **D** (g1, value 1) flips to 0, and no neighbors change.  
  - Clicking **B** (g1, value 1) flips to 0, and no neighbors change.  

**Glyph g2**  
- **Rule**: When a cell with glyph `g2` is clicked and its value is `1`, it flips to `0`.  
- **Neighbor Effect**: The **right neighbor** is flipped if its original value is `0`.  
- **Evidence**:  
  - Clicking **E** (g2, value 1) flips to 0, and its right neighbor **F** (value 0) flips to 1.  
  - Clicking **F** (g2, value 1) flips to 0, and its right neighbor **G** (value 1) remains 1.  

**Glyph g3**  
- **Rule**: When a cell with glyph `g3` is clicked and its value is `0`, it flips to `1`.  
- **Neighbor Effect**: The **left neighbor** is flipped if its original value is `0`.  
- **Evidence**:  
  - Clicking **C** (g3, value 0) flips to 1, and its left neighbor **B** (value 0) flips to 1.  
  - The down neighbor **D** (value 0) remains 0, indicating no effect from the down direction.  

---

### Application Procedure  
1. **Identify the glyph of the clicked cell** (e.g., `g1`, `g2`, or `g3`).  
2. **Check the original value** of the clicked cell:  
   - If the glyph is `g1` and the value is `1`, it flips to `0`.  
   - If the glyph is `g2` and the value is `1`, it flips to `0`, and the right neighbor is flipped if it is `0`.  
   - If the glyph is `g3` and the value is `0`, it flips to `1`, and the left neighbor is flipped if it is `0`.  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** and ignore out-of-bounds neighbors.  

**Unresolved Cases**:  
- The rules for `g3` do not specify behavior for down neighbors (e.g., clicking **E** (g3) would not affect **G**).  
- The rules for `g2` assume a rightward stencil, but this may vary for other positions.  

**Terminal Reward**:  
- A recorded attempt earns `1` if the final board matches the goal (`101000110`), otherwise `0`.  

This skill is derived from the observed trajectory and applies to the given instance.
</trajectory_skill>

<trajectory_skill id="H19">


```markdown
# Skill: State-Transition Rules for Glyphs g1, g2, and g3

## Supported Rules

### **g1**
- **Rule**: Clicking a cell with glyph `g1` flips its value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: 
  - Clicking `B` (g1, 0) → flips to 1 (step 1).
  - Clicking `D` (g1, 1) → flips to 0 (step 4).
  - Clicking `B` (g1, 1) → flips to 0 (step 5).
  - All clicks on `g1` result in the cell's value being inverted, with no neighbor changes.

### **g2**
- **Rule**: Clicking a cell with glyph `g2` flips its value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: 
  - Clicking `G` (g2, 0) → flips to 1 (step 3).
  - No other `g2` clicks are observed, but the rule aligns with the observed flip behavior.

### **g3**
- **Rule**: Clicking a cell with glyph `g3` flips its value (0→1 or 1→0). No neighbors are affected.
- **Evidence**: 
  - Clicking `A` (g3, 0) → flips to 1 (step 2).
  - Clicking `C` (g3, 1) → flips to 0 (step 6).
  - All `g3` clicks result in the cell's value being inverted, with no neighbor changes.

## Application Procedure
1. **Identify the glyph of the clicked cell** (e.g., `g1`, `g2`, or `g3`).
2. **Check the current value** of the clicked cell (0 or 1).
3. **Flip the cell's value** (0→1 or 1→0).
4. **No neighbors are modified** regardless of their original state or the clicked cell's value.
5. **Repeat** for subsequent clicks, ensuring all changes are applied simultaneously based on the original board state.

## Unresolved Cases
- The problem statement mentions that "even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1." However, in the observed trajectory, no neighbor changes occurred for any glyph. This suggests that the rules may be simpler than described, or that the observed trajectory does not cover cases where neighbors are affected. Further observations would be needed to confirm or refine the rules.

## Cited Trajectory
- **Trajectory ID**: H19
- **Key Observations**: All clicks on `g1`, `g2`, and `g3` resulted in the clicked cell's value being flipped, with no changes to neighboring cells. The final state matched the goal, confirming the rules' validity in this context.
```
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: Clicking a g1 cell toggles its value (0 ↔ 1).  
  - **Evidence**:  
    - Clicking **D (g1, 1)** → D becomes 0.  
    - Clicking **H (g1, 0)** → H becomes 1.  
    - Clicking **D (g1, 0)** → D becomes 1.  
    - Clicking **B (g1, 0)** → B remains 0 (untested possibility).  
  - **Uncertainty**: The seventh step (clicking B) contradicts the toggle rule. This may indicate a boundary condition or neighbor-dependent rule not fully observed.  

#### **Glyph g2**
- **Rule**: Clicking a g2 cell toggles its value (0 ↔ 1).  
  - **Evidence**:  
    - Clicking **G (g2, 0)** → G becomes 1.  
    - Clicking **G (g2, 1)** → G becomes 0 (not observed in trajectories).  
  - **Applicability**: Applies to all g2 cells regardless of state.  

#### **Glyph g3**
- **Rule**: Clicking a g3 cell toggles its value only if it is 1. If it is 0, it remains unchanged.  
  - **Evidence**:  
    - Clicking **A (g3, 1)** → A becomes 0.  
    - Clicking **I (g3, 0)** → I remains 0.  
  - **Uncertainty**: The rule may depend on neighbors, as seen in the seventh step for g1.  

---

### **Application Procedure**
1. **For g1**:  
   - Click a g1 cell. If it is 1, it becomes 0; if it is 0, it becomes 1.  
   - **Note**: Boundary cases (e.g., corner cells) may require neighbor checks, but no evidence confirms this.  

2. **For g2**:  
   - Click a g2 cell. It toggles regardless of its current state.  

3. **For g3**:  
   - Click a g3 cell. If it is 1, it becomes 0; if it is 0, it remains 0.  

---

### **Unresolved Cases**
- **g1**: The seventh step (clicking B) did not toggle, suggesting a possible dependency on neighbors or boundary conditions not observed in the trajectories.  
- **g3**: The rule may be influenced by neighbors, but no evidence confirms this.  

This skill is based on observed transitions and may require further testing for edge cases.
</trajectory_skill>