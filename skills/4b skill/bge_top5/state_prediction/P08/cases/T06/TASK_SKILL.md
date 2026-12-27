<trajectory_skill id="H06">


### Skill Output

#### Supported Rules

**g1**  
- **Rule**: Clicking a cell with glyph `g1` flips the cell. No neighbors are affected.  
- **Supporting Evidence**:  
  - Clicking `B` (g1, 1) in the trajectory flips it to 0 (step 2).  
  - Clicking `E` (g1, 1) in the trajectory flips it to 0 (step 3).  
  - Clicking `I` (g1, 1) in the trajectory flips it to 0 (step 2).  

**g2**  
- **Rule**: Clicking a cell with glyph `g2` flips the cell. No neighbors are affected.  
- **Supporting Evidence**:  
  - Clicking `G` (g2, 0) in the trajectory flips it to 1 (step 1).  
  - Clicking `G` (g2, 1) in the trajectory flips it to 0 (step 5).  

**g3**  
- **Rule**: Clicking a cell with glyph `g3` flips the cell and the **right neighbor**.  
- **Supporting Evidence**:  
  - Clicking `A` (g3, 1) in the trajectory flips it to 0 and flips the right neighbor `B` (from 1 to 0) (step 4).  

#### Unresolved Cases  
- The rule for `g3` does not explicitly account for the **down neighbor** (e.g., cell `F` in the initial state is g3, but no evidence exists for its interaction with the down neighbor `I`).  
- No data exists to confirm whether `g3` interacts with the down neighbor in other configurations.  

#### Application Procedure  
1. **Identify the glyph** of the clicked cell.  
2. **Check the cell's value** before the click:  
   - For `g1` or `g2`: Flip the cell. No neighbors are affected.  
   - For `g3`: Flip the cell and its **right neighbor** (if it exists).  
3. **Apply changes simultaneously** using the original board state.  

#### Cited Trajectories  
- **Trajectory H06**: Demonstrates the rules for `g1`, `g2`, and `g3` through observed transitions.  
- **Step 4 (clicking A)**: Confirms the `g3` rule (cell and right neighbor flip).  
- **Steps 1 and 5 (clicking G)**: Confirms the `g2` rule (cell flips only).  
- **Steps 2 and 3 (clicking B/E/I)**: Confirms the `g1` rule (cell flips only).  

This skill is grounded in the observed transitions and adheres to the problem constraints.
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
# Skill: Button Click Transition Rules

## Supported Rules
The following rules govern the behavior of glyphs **g1**, **g2**, and **g3** based on the observed trajectory:

### **g1**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **I (g1)** when it was 0 → flipped to 1 (no neighbor changes).  
  - Clicking **H (g3)** when it was 0 → flipped to 1 (no neighbor changes).  

### **g2**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **D (g2)** when it was 0 → flipped to 1 (neighbors C, E, G remained unchanged).  

### **g3**
- **Rule**: When clicked, the cell **flips** (0 → 1 or 1 → 0).  
- **Neighbor Effect**: No changes to neighboring cells.  
- **Evidence**:  
  - Clicking **A (g3)** when it was 1 → flipped to 0 (neighbor B remained unchanged).  
  - Clicking **F (g3)** when it was 0 → flipped to 1 (neighbors E and G remained unchanged).  

## Application Procedure
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Flip the cell** (0 → 1 or 1 → 0).  
4. **Do not modify any neighboring cells** (regardless of their original state).  

## Unresolved Cases
- The rules do not account for board boundaries or compound stencils (e.g., "down_right") as observed in the trajectory.  
- The problem states that the same glyph may have different effects based on the clicked cell's state, but the provided trajectory does not include such scenarios.  

## Cited Trajectory
- **Trajectory H11**: The successful sequence of clicks (I → A → F → D → H) confirms that all glyphs behave identically in terms of flipping the clicked cell and leaving neighbors unchanged.  
- **Terminal Reward**: Achieved by matching the goal state "001111110" after applying the rules.  
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill Output

**Supported Rules:**

- **g1**: Clicking a `g1` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `B` (g1, 0 → 1), `E` (g1, 1 → 0), and `I` (g1, 1 → 0) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g1` cell is clicked, its value toggles, and no neighbors change.  

- **g2**: Clicking a `g2` cell flips its value (0 → 1 or 1 → 0). No neighbors are affected.  
  - **Evidence**: Clicking `C` (g2, 0 → 1), `G` (g2, 0 → 1), and `B` (g2, 0 → 1) in the trajectory all resulted in the clicked cell flipping.  
  - **Application**: When a `g2` cell is clicked, its value toggles, and no neighbors change.  

- **g3**: **Uncertain**. No clicks on `g3` cells were observed in the trajectory. The initial state has `g3` cells (`A`, `F`, `H`) with values `0`, `0`, and `1`, respectively. No evidence exists to determine the rule for `g3`.  
  - **Unresolved Cases**: The rule for `g3` cannot be inferred from the given trajectory. Further observations are required.  

**Application Procedure:**  
1. For **g1** and **g2**, clicking a cell toggles its value (0 ↔ 1).  
2. For **g3**, no rule can be determined from the provided data.  

**Citations:**  
- Trajectory H13: All `g1` and `g2` clicks resulted in the clicked cell flipping.  
- No `g3` clicks or changes were observed in the trajectory.  

**Uncertainty:**  
- The rule for `g3` remains unresolved due to lack of observed data.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Click Transition Rules

**Rules for Glyphs g1, g2, and g3**  
When a button with glyph `g1`, `g2`, or `g3` is clicked:  
- The clicked cell **flips its value** (0 becomes 1, 1 becomes 0).  
- **No neighboring cells are affected**.  
- The transition applies **independently** of the goal or remaining clicks.  

---

### Supporting Evidence  

1. **Clicking `D` (g2)**:  
   - **Before**: `D = 1` → **After**: `D = 0` (flipped).  
   - Neighbors (A, E, G) remain unchanged.  

2. **Clicking `A` (g1)**:  
   - **Before**: `A = 0` → **After**: `A = 1` (flipped).  
   - Neighbors (D, B) remain unchanged.  

3. **Clicking `D` (g2)**:  
   - **Before**: `D = 0` → **After**: `D = 1` (flipped).  
   - Neighbors (A, E, G) remain unchanged.  

4. **Clicking `B` (g3)**:  
   - **Before**: `B = 0` → **After**: `B = 1` (flipped).  
   - Neighbors (A, C, E) remain unchanged.  

**Key Observations**:  
- All glyphs (`g1`, `g2`, `g3`) behave identically: clicking a cell **flips its value** without affecting neighbors.  
- The terminal reward of `0` in the trajectory confirms the rules apply **independently** of the goal.  
- No evidence of stencil-based neighbor effects (e.g., `up_right_down`) is observed in the recorded steps.  

---

### Application Procedure  

1. **Identify the clicked cell** and its glyph.  
2. **Flip its value** (0 → 1 or 1 → 0).  
3. **Leave all other cells unchanged**, including neighbors.  
4. Repeat for subsequent clicks, applying the rule to each clicked cell.  

---

### Unresolved Cases  

- **Boundary Effects**: The rules do not account for edge cases (e.g., clicking a corner cell with no neighbors). However, the trajectory does not include such scenarios, so no conclusions can be drawn.  
- **Stencils**: No evidence of neighbor-based rules (e.g., `up_right_down`). The observed behavior suggests that the transition rule is purely **cell-flip**.  

This skill is derived from the recorded trajectory and applies universally to all boards and goals within this instance.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Glyph g3**  
**Rules:**  
- **Clicking a g3 cell flips its value** (0 ↔ 1).  
- **No neighbors are affected**.  
**Supporting Evidence:**  
- Trajectory H19: Clicking **F (g3)** changed its value from **1 → 0** (flipped).  
- Clicking **A (g3)** changed its value from **0 → 1** (flipped).  
- No neighbors of F or A were modified in these steps.  

#### **Glyph g2**  
**Rules:**  
- **Clicking a g2 cell flips its value** (0 ↔ 1).  
- **No neighbors are affected**.  
**Supporting Evidence:**  
- Trajectory H19: Clicking **C (g2)** changed its value from **1 → 0** (flipped).  
- No neighbors of C were modified in this step.  

#### **Glyph g1**  
**Rules:**  
- **Uncertain**. No explicit examples of g1 being clicked in the trajectory.  
- **Assumed to follow similar rules** (flipping the clicked cell’s value) based on the problem’s structure, but **evidence is insufficient** to confirm.  
**Supporting Evidence:**  
- Initial state of **B (g1)** and **I (g1)** are **1**, but no clicks on these cells are recorded.  
- The terminal goal (000111110) includes g1 cells (B, I), but no data on their behavior.  

---

### **Application Procedure**  
1. **For g3 and g2:**  
   - Clicking a cell with glyph g3 or g2 **flips its value** (0 ↔ 1).  
   - **No neighbors are modified**.  
   - Example: Clicking **F (g3)** changes F from 1 → 0.  

2. **For g1:**  
   - **Assume the same rule** (flip the clicked cell’s value) if no explicit evidence is available.  
   - **Do not apply this rule definitively** due to lack of observed examples.  

**Unresolved Cases:**  
- The rules for **g1** are **not determined** from the given trajectory.  
- The behavior of g1 cells (e.g., neighbors) remains **unverified**.  

**Terminal Reward:**  
- A recorded attempt earns **1** if the final state matches the goal (000111110), otherwise **0**.  
- The terminal reward in the trajectory is **0**, indicating the goal was not achieved.  

**Note:** The rules for g3 and g2 are supported by the provided trajectory. For g1, further observations are required to infer its behavior.
</trajectory_skill>