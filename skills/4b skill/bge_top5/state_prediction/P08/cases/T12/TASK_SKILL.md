<trajectory_skill id="H04">


### Skill: State-Transition Rules for Glyphs g1, g2, and g3

#### **g1**  
- **Rule**: Clicking a `g1` button **flips** its state (0 → 1, 1 → 0).  
- **Evidence**:  
  - Step 3: Clicking `I` (g1) when it was 0 → flipped to 1.  
  - No other steps involve `g1` clicks, but the rule is consistent with the observed flip.  

#### **g2**  
- **Rule**: Clicking a `g2` button **flips** its state (0 → 1, 1 → 0).  
- **Evidence**:  
  - Step 1: Clicking `C` (g2) when it was 1 → flipped to 0.  
  - Step 5: Clicking `G` (g2) when it was 1 → flipped to 0.  
  - Step 6: Clicking `D` (g2) when it was 1 → flipped to 0.  

#### **g3**  
- **Rule**: Clicking a `g3` button **flips** its state to 0 **if it was 1**; if it was 0, **no change**.  
- **Evidence**:  
  - Step 2: Clicking `H` (g3) when it was 1 → flipped to 0.  
  - Step 4: Clicking `A` (g3) when it was 0 → **no change**.  

---

### **Applicability and Uncertainties**  
- **g1** and **g2** rules are confirmed by observed flips in their respective clicks.  
- **g3** rule is supported by the behavior of `H` (step 2) and `A` (step 4).  
- **Unresolved Cases**:  
  - No evidence for `g3` behavior when the cell is 0 and neighbors are involved.  
  - No examples of `g1` or `g2` affecting neighbors, so rules are limited to the clicked cell.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked button (e.g., `g1`, `g2`, or `g3`).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. Apply the rule:  
   - **g1/g2**: Flip the clicked cell (0 → 1, 1 → 0).  
   - **g3**: If the cell is 1 → flip to 0; if 0 → no change.  
4. **No neighbors are affected** unless the rule explicitly includes them (not observed in this instance).  

This skill is grounded in the observed trajectory (H04) and applies to all boards and goals as described.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: State-Transition Rules for Glyphs g1, g2, g3

**Rules for g1, g2, and g3:**
- **Clicking a cell with glyph X (g1/g2/g3) flips its value (0 → 1 or 1 → 0).**
- **No neighbors are affected** by the click. The clicked cell's value is updated independently of its neighbors.

---

### **Supporting Evidence**

1. **g1 (E, A, H):**
   - **Clicking E (0 → 1):** In step 3, E (g1) changes from 0 to 1. No neighbors (D=1, F=1, B=1, G=0) change.
   - **Clicking A (1 → 0):** In step 6, A (g1) changes from 1 to 0. No neighbors (B=1, C=1) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

2. **g2 (C, G):**
   - **Clicking C (0 → 1):** In step 1, C (g2) changes from 0 to 1. No neighbors (B=1, D=0) change.
   - **Clicking G (0 → 1):** In step 5, G (g2) changes from 0 to 1. No neighbors (F=1, H=1) change.

3. **g3 (F, H):**
   - **Clicking F (0 → 1):** In step 2, F (g3) changes from 0 to 1. No neighbors (E=0, G=0) change.
   - **Clicking H (1 → 0):** In step 4, H (g3) changes from 1 to 0. No neighbors (G=0, I=1, E=0) change.

---

### **Application Procedure**

1. **Identify the glyph of the clicked cell** (g1/g2/g3).
2. **Check the cell's current value** (0 or 1).
3. **Flip the cell's value** (0 → 1 or 1 → 0).
4. **No neighbors are updated** during the transition.
5. **Repeat** for all clicks in the sequence, using the original board state for calculations.

---

### **Unresolved Cases**

- The problem states that **same glyphs may affect neighbors differently** based on the clicked cell's value, but **no neighbor changes** were observed in any of the trajectories. This suggests that the rules for all glyphs are **identical** (flip the clicked cell only), or that the neighbor_table entries for all glyphs are **00, 01, 10, 11 → 0, 0, 0, 0**, meaning no changes to neighbors. This remains unconfirmed due to limited data.
</trajectory_skill>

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