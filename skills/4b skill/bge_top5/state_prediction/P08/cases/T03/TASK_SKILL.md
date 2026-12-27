<trajectory_skill id="H10">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1**
- **Rule**: When the clicked cell is **0**, it **flips to 1**. The **lower** and **right** neighbors are **flipped if their original state is 0**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 1**: Clicking **E (g1, 0)** flips **E** to 1 and **H (lower neighbor)** from 0 to 1.  
  - **Trajectory H10, Step 2**: Clicking **B (g1, 0)** flips **B** to 1, with no changes to neighbors (A, E, C).  
  - **Trajectory H10, Step 4**: Clicking **G (g2, 1)** flips **G** to 0, with no neighbor changes.  

#### **Glyph g2**
- **Rule**: When the clicked cell is **1**, it **flips to 0**. **No neighbors are affected**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 4**: Clicking **G (g2, 1)** flips **G** to 0, with neighbors **D (1)** and **H (1)** unchanged.  

#### **Glyph g3**
- **Rule**: When the clicked cell is **0**, it **flips to 1**. **No neighbors are affected**.  
- **Supporting Evidence**:  
  - **Trajectory H10, Step 3**: Clicking **F (g3, 0)** flips **F** to 1, with neighbors **C (1)**, **E (1)**, and **I (1)** unchanged.  

---

### Application Procedure
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original state** of the clicked cell:  
   - If **g1** and the cell is **0**, flip it to **1**. Flip **lower** and **right neighbors** if their original state is **0**.  
   - If **g2** and the cell is **1**, flip it to **0**. No neighbors are affected.  
   - If **g3** and the cell is **0**, flip it to **1**. No neighbors are affected.  
3. **Apply changes simultaneously** using the original board state.  
4. **Clip at boundaries** and **ignore out-of-bounds neighbors**.  

---

### Uncertainties
- **g1** rules may depend on the **stencil** (e.g., "down_right"), but the exact neighbor selection is not explicitly defined in the problem.  
- **g1** behavior in some cases (e.g., F in Step 1) is ambiguous, but the observed data supports the inferred rule.  
- **g2** and **g3** rules are fully supported by the trajectory.  

This skill is derived from the observed transitions in the provided trajectory and applies to all boards and goals.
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

<trajectory_skill id="H18">


### Skill Output

#### **Rules for Glyphs g1, g2, and g3**

**g1**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking B (g1, value 0) in step 6 flips it to 1.  
- No evidence for g1 being clicked on 1, but the rule is inferred based on the flip behavior.  

**g2**  
- **When clicked on 1**: The cell flips to 0.  
- **When clicked on 0**: The cell flips to 1.  
**Evidence**:  
- Clicking D (g2, value 1) in step 1 flips it to 0.  
- No evidence for g2 being clicked on 0, but the rule is inferred based on the flip behavior.  

**g3**  
- **When clicked on 0**: The cell flips to 1.  
- **When clicked on 1**: The cell flips to 0.  
**Evidence**:  
- Clicking F (g3, value 1) in step 2 flips it to 0.  
- Clicking A (g3, value 0) in step 7 flips it to 1.  

#### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1) before the click.  
3. **Flip the cell** to 1 if it was 0, or to 0 if it was 1.  
4. **No neighbors are affected** (clipped at boundaries, no chained clicks).  

#### **Unresolved Cases**  
- **g1, g2, g3** rules are inferred based on single examples (e.g., g1 clicked on 0).  
- The problem states that rules depend on both the clicked cell and neighbor values, but **no neighbor changes** were observed in the trajectory. This suggests the neighbor_table entries are all 0 (no changes), but this is untested.  
- The rule for g1/g2/g3 is **always to flip the clicked cell**, regardless of its original value.  

#### **Supported Rules**  
- **g1, g2, g3** all flip the clicked cell (0 → 1 or 1 → 0) when clicked.  
- **No neighbor changes** observed in the trajectory, implying neighbor_table entries are 0 for all (clicked, neighbor) pairs.  

#### **Terminal Reward**  
- **1** if the final board matches the goal (e.g., "101010000" in the example).  
- **0** otherwise.  

This skill applies to all boards and goals, based on the observed behavior in the provided trajectory.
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