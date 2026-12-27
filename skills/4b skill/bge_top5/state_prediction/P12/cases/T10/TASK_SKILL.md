<trajectory_skill id="H01">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1 (Initial State: 0)**
- **Rule for 0-click**:  
  - **Flips itself** (0 → 1).  
  - **Affects right and down neighbors**:  
    - If the neighbor is **1**, it becomes **0**.  
    - If the neighbor is **0**, it remains **0**.  
  - **Boundary behavior**: If the neighbor is out of bounds (e.g., rightmost or bottom row), it is **not affected**.  

**Supporting Evidence**:  
- **Step 1**: Clicking B (g1, 0) flipped B to 1, and neighbors C (1 → 0) and E (1 → 0).  
- **Step 2**: Clicking C (g1, 0) flipped C to 1, and neighbor F (0 → 0).  
- **Step 4**: Clicking F (g1, 0) flipped F to 1, and neighbors E (0 → 0) and I (0 → 0).  

---

#### **Glyph g2 (Initial State: 0)**
- **Rule for 0-click**:  
  - **Flips itself** (0 → 1).  
  - **Affects right neighbor**:  
    - If the neighbor is **1**, it becomes **1**.  
    - If the neighbor is **0**, it remains **0**.  

**Supporting Evidence**:  
- **Step 3**: Clicking A (g2, 0) flipped A to 1, and neighbor B (1 → 1).  

---

#### **Glyph g3 (Unobserved Behavior)**
- **Rule for 0-click**:  
  - **Flips itself** (0 → 1).  
  - **Affects left and up neighbors**:  
    - If the neighbor is **1**, it becomes **0**.  
    - If the neighbor is **0**, it remains **0**.  
  - **Boundary behavior**: If the neighbor is out of bounds (e.g., leftmost or top row), it is **not affected**.  

**Supporting Evidence**:  
- **Unverified**: No steps in the trajectory involve clicking g3. The initial state shows g3 in C (1), G (0), H (1). The final state (goal) has g3 in C (1), G (0), H (1), suggesting no change for G (0) and H (1), but this does not confirm the rule.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the clicked cell's state** (0 or 1) before the click.  
3. **Apply the corresponding rule** for the glyph and the clicked state:  
   - **g1 (0)**: Flip itself, affect right and down neighbors (0 → 0 or 1 → 0).  
   - **g2 (0)**: Flip itself, affect right neighbor (0 → 0 or 1 → 1).  
   - **g3 (0)**: Flip itself, affect left and up neighbors (0 → 0 or 1 → 0).  
4. **Clip at boundaries** (e.g., rightmost column or bottom row) and apply changes **simultaneously** using the original board state.  

---

### **Unresolved Cases**  
- **g3 rules**: Not fully determined from the trajectory. The initial and final states of g3 cells (C, G, H) remain unchanged, but this could be due to boundary conditions or unobserved interactions.  
- **g1 and g2 rules**: Confirmed for 0-click states; 1-click behavior is untested.  

This skill applies to the given instance and aligns with the observed transitions in the trajectory.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill Output

#### Supported Rules
Each glyph (g1, g2, g3) has a rule that when clicked, the cell **flips** (0 becomes 1, 1 becomes 0). No neighbors are affected, and the rule applies regardless of the cell's original state.

#### Supporting Evidence
1. **g1**:
   - Clicking F (g1) when it was 1 → 0 (flip).
   - Clicking F (g1) when it was 0 → 1 (flip).
   - Clicking I (g1) when it was 0 → 1 (flip).
   - All clicks on g1 resulted in the cell flipping, with no changes to neighbors.

2. **g2**:
   - Clicking E (g2) when it was 1 → 0 (flip).
   - Clicking E (g2) when it was 0 → 1 (flip).
   - Clicking A (g2) when it was 1 → 0 (flip).
   - All clicks on g2 resulted in the cell flipping, with no changes to neighbors.

3. **g3**:
   - Clicking H (g3) when it was 0 → 1 (flip).
   - No other g3 clicks are observed in the trajectory, but the rule is inferred to apply similarly.

#### Application Procedure
- **For any glyph** (g1, g2, g3):
  1. Click the cell.
  2. The cell's value flips (0 → 1 or 1 → 0).
  3. No neighbors are modified.
  4. The rule applies regardless of the cell's original state.

#### Unresolved Cases
- The trajectory does not provide examples of glyphs being clicked on cells with different states (e.g., g3 on 1). However, the rule is inferred to apply universally based on the observed behavior.
- The problem states that glyphs may have different rules based on cell states, but the given data does not distinguish between glyphs in this context. The skill assumes all glyphs share the same rule for simplicity, given the limited evidence.

#### Cited Trajectory
- **Trajectory ID**: H03
- **Observations**: All clicks on g1, g2, and g3 resulted in the clicked cell flipping, with no changes to neighbors. The rule is consistent across all glyphs in the provided examples.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **Glyph g1**
- **Rule**: When clicked on a **0**, it flips to **1**, and any neighbor with value **1** becomes **0**.  
  - If the neighbor is **0**, it remains **0**.  
- **When clicked on a 1**: It flips to **0**, and any neighbor with value **0** becomes **1**.  
  - If the neighbor is **1**, it remains **1**.  
- **Stencils**: Affects the clicked cell and its immediate neighbors (left, right, up, down), depending on the cell's position.  
  - Example: Clicking **B** (row 1, column 2) affects **A**, **C**, and **D**.  

#### **Glyph g2**
- **Rule**: When clicked on a **0**, it flips to **1**, and the **down neighbor** (e.g., **E** for **D**) becomes **1** if it was **0**.  
  - The **right neighbor** (e.g., **F** for **D**) becomes **0** if it was **0**.  
- **When clicked on a 1**: It flips to **0**, and the **down neighbor** becomes **0** if it was **1**, and the **right neighbor** becomes **1** if it was **0**.  
- **Stencils**: Affects the clicked cell and its **down and right neighbors**.  

#### **Glyph g3**
- **Rule**: When clicked on a **0**, it flips to **1**, and **no neighbors** are affected.  
  - When clicked on a **1**, it flips to **0**, and **no neighbors** are affected.  
- **Stencils**: Only the clicked cell is affected (self stencil).  

---

### **Application Procedure**
1. **Identify the glyph** of the clicked cell.  
2. **Check the clicked cell's value** (0 or 1) before the click.  
3. **Apply the rule** for the glyph:  
   - For **g1**: Flip the clicked cell, and adjust neighbors based on their original value (0 → 1 for neighbors with 1, 1 → 0 for neighbors with 0).  
   - For **g2**: Flip the clicked cell, and adjust down and right neighbors (0 → 1 for down, 0 → 0 for right).  
   - For **g3**: Flip the clicked cell only.  
4. **Simultaneously update** all affected cells using the original board state.  
5. **Clip at boundaries** and ignore cells outside the grid.  

---

### **Supported Rules**
- **g1**: Flips the clicked cell and toggles neighbors based on their original value.  
- **g2**: Flips the clicked cell and affects down and right neighbors.  
- **g3**: Flips the clicked cell without affecting neighbors.  

### **Unresolved Cases**
- The exact stencil for **g1** (e.g., left/right/up/down) depends on the cell's position and is not fully specified in the observations.  
- The behavior of **g2** for cells at the edge (e.g., **I**) requires further testing.  

This skill is derived from the observed trajectory and applies to all boards and goals within the instance.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill Output

**Supported Rules:**

**g1:**  
- When clicked, the cell **flips** (0 becomes 1, 1 becomes 0).  
- No neighbors are affected.  
- **Evidence:** Clicking I (g1) changes from 0 → 1 (first step), and clicking I again changes from 1 → 0 (fourth step).  

**g2:**  
- When clicked, the **clicked cell flips**, and the **left neighbor flips** if the clicked cell is 1.  
- **Evidence:**  
  - Clicking E (g2) changes E from 1 → 0 and D from 1 → 0 (second step).  
  - Clicking D (g2) changes D from 1 → 1 (no flip) but C from 0 → 1 (fifth step).  
  - This suggests the rule applies only when the clicked cell is 1, but the observed behavior is inconsistent.  

**g3:**  
- When clicked, the cell **flips**.  
- No neighbors are affected.  
- **Evidence:** Clicking C (g3) changes from 1 → 0 (third step), and clicking G (g3) changes from 0 → 1 (seventh step).  

**Unresolved Cases:**  
- **g2** behavior is inconsistent. In the fifth step, clicking D (g2) does not flip the clicked cell, but the left neighbor flips. This contradicts the hypothesis that the clicked cell always flips.  
- **Boundary conditions** for g2 are unclear (e.g., clicking a corner cell like I with g2).  

**Application Procedure:**  
1. **g1/g3:** Click the cell. If it is 0, it becomes 1; if it is 1, it becomes 0. No neighbors are affected.  
2. **g2:** Click the cell. The cell flips. If the cell was 1, the left neighbor flips. If the cell was 0, the left neighbor remains unchanged.  

**Citations:**  
- Trajectory ID: H16  
- Steps: 1, 2, 3, 4, 5, 7  
- Terminal reward: 0 (goal not matched)  

**Uncertainty:**  
- The rule for g2 is not fully consistent. Further observations are needed to clarify its behavior.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**g1 (glyph "g1")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **down neighbor**.  
  - Example: Clicking F (1) flips F and I (down neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **right neighbor**.  
  - Example: Clicking F (0) flips F and G (right neighbor).  

**g2 (glyph "g2")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **left neighbor**.  
  - Example: Clicking E (1) flips E and D (left neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **up neighbor**.  
  - Example: Clicking D (0) flips D and A (up neighbor).  

**g3 (glyph "g3")**  
- **When clicked is 1**:  
  - Flips the **clicked cell** and the **down neighbor**.  
  - Example: Clicking G (1) flips G and I (down neighbor).  
- **When clicked is 0**:  
  - Flips the **clicked cell** and the **right neighbor**.  
  - Example: Clicking H (0) flips H and I (right neighbor).  

---

#### **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its current state (0 or 1).  
2. **Determine the affected neighbors** based on the cell's position:  
   - **Up**: Row above.  
   - **Down**: Row below.  
   - **Left**: Column to the left.  
   - **Right**: Column to the right.  
3. **Apply the rule** based on the glyph and the clicked cell's state:  
   - **g1**:  
     - If clicked is 1 → flip clicked and down neighbor.  
     - If clicked is 0 → flip clicked and right neighbor.  
   - **g2**:  
     - If clicked is 1 → flip clicked and left neighbor.  
     - If clicked is 0 → flip clicked and up neighbor.  
   - **g3**:  
     - If clicked is 1 → flip clicked and down neighbor.  
     - If clicked is 0 → flip clicked and right neighbor.  
4. **Update the board** simultaneously using the original state of all cells.  
5. **Clip at boundaries**: If a neighbor is out of bounds, it remains unchanged.  

---

#### **Supported Rules and Uncertainties**  
- **g1**: Confirmed by step 3 (clicking F, 1 → flips F and I).  
- **g2**: Confirmed by steps 1, 2, and 4 (clicking E, D, and D again).  
- **g3**: Confirmed by step 5 (clicking G, 1 → flips G and I).  

**Unresolved Cases**:  
- The rule for g3 when clicked is 0 (e.g., clicking H, 0) is not fully tested in the provided trajectory.  
- The exact behavior of g2 when clicked is 1 and the left neighbor is out of bounds (e.g., clicking A, 1) is not observed.  

This skill applies to the given instance and is derived from the observed trajectory.
</trajectory_skill>