<trajectory_skill id="H06">


### Skill: State Transition Rules for Glyphs in Instance P06

#### **Glyph g1**
- **Rule**:  
  - When a **g1** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g1** cell is clicked and its value is **1**, flip **the clicked cell and its right neighbor**.  

- **Evidence**:  
  - **Step 1**: Clicking **I (g1, value 0)** flipped **I** from 0→1.  
  - **Step 4**: Clicking **G (g1, value 1)** flipped **G** (1→0) and **H** (1→0).  

- **Application**:  
  - For a **g1** cell, check its pre-click value. If **0**, flip only itself. If **1**, flip itself and the cell to its right (if in bounds).  

---

#### **Glyph g3**
- **Rule**:  
  - When a **g3** cell is clicked and its value is **0**, flip **only the clicked cell** (self-only).  
  - When a **g3** cell is clicked and its value is **1**, **no evidence** is available to determine the effect.  

- **Evidence**:  
  - **Step 2**: Clicking **F (g3, value 0)** flipped **F** from 0→1.  
  - **Step 3**: Clicking **D (g3, value 0)** flipped **D** from 0→1.  

- **Application**:  
  - For a **g3** cell, check its pre-click value. If **0**, flip only itself. If **1**, the rule is **unknown** based on this trajectory.  

---

#### **Glyph g2**
- **Rule**:  
  - **No evidence** is available to determine the transition rules for **g2** in this trajectory.  

- **Evidence**:  
  - None of the clicked buttons in this trajectory were **g2** (buttons A, C, H).  

- **Application**:  
  - Insufficient data to infer rules for **g2**. Further observations are required.  

---

### Summary  
This skill applies to the **P06** instance. Rules for **g1** are fully determined, **g3** is partially determined (only for 0-value clicks), and **g2** remains unknown. Use these rules to predict board states for future clicks, noting uncertainties where applicable.
</trajectory_skill>

<trajectory_skill id="H14">


# Skill for Instance P06

## Glyph g1
**Rule**: When a cell with glyph `g1` is clicked:
- If the clicked cell was **1** before the click, **flip the clicked cell and its right neighbor** (if the neighbor exists within bounds). If the right neighbor is out of bounds, only the clicked cell is flipped.
- If the clicked cell was **0** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 1**: Clicking `I` (g1, value 1) flipped only `I` (since it's at column 3, no right neighbor).
- **Step 2**: Clicking `G` (g1, value 1) flipped `G` and its right neighbor `H`.

## Glyph g3
**Rule**: When a cell with glyph `g3` is clicked:
- If the clicked cell was **0** before the click, **flip only the clicked cell**.
- If the clicked cell was **1** (not observed in this trajectory), the rule is unknown.

**Evidence**:
- **Step 3**: Clicking `B` (g3, value 0) flipped only `B`.
- **Step 4**: Clicking `F` (g3, value 0) flipped only `F`.

## Glyph g2
**Rule**: No data is available in the provided trajectory to determine the transition rules for `g2`. Further observations are required.

**Unresolved Cases**:
- The behavior of `g2` when clicked on 0 or 1 is not observed in this trajectory. Alternative explanations cannot be ruled out without additional data.

---

### Application Procedure
- For a new board, apply the rules for `g1` and `g3` as described. For `g2`, avoid making assumptions and consult additional data if necessary. Always apply changes simultaneously using the original board state, clipping at boundaries.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P06

## Glyph g1 Rules
**Observation:** Clicking a g1 cell on value 1 flips the cell itself, its right neighbor (if exists), and its down neighbor (if exists). Clicking a g1 cell on value 0 flips the cell itself and its right neighbor (if exists).  
**Supporting Evidence:**  
- Step 2 (click E): g1 (value 1) flipped self (E), right (F), and down (H).  
- Step 4 (click G): g1 (value 1) flipped self (G) and right (H).  
- Step 7 (click G): g1 (value 0) flipped self (G) and right (H).  

**Application:** When clicking a g1 cell, check its original value. If 1, flip self, right (if exists), and down (if exists). If 0, flip self and right (if exists).  

---

## Glyph g2 Rules  
**Observation:** Clicking a g2 cell on value 1 flips the cell itself and its left neighbor (if exists).  
**Supporting Evidence:**  
- Step 1 (click C): g2 (value 1) flipped self (C) and left (B).  
- Step 5 (click A): g2 (value 1) flipped self (A) only (no left neighbor).  

**Application:** When clicking a g2 cell, if its original value is 1, flip self and left neighbor (if exists).  
**Uncertainty:** No observations for g2 when clicked on 0.  

---

## Glyph g3 Rules  
**Observation:** Clicking a g3 cell on value 1 flips only the cell itself.  
**Supporting Evidence:**  
- Step 3 (click F): g3 (value 1) flipped self (F).  
- Step 6 (click B): g3 (value 1) flipped self (B).  

**Application:** When clicking a g3 cell, if its original value is 1, flip only self.  
**Uncertainty:** No observations for g3 when clicked on 0.  

---

## Summary  
- **g1**: Depends on original value (0 or 1).  
- **g2**: Only rule for value 1 is known (flip self and left).  
- **g3**: Only rule for value 1 is known (flip self).  
- **Unresolved Cases**: g2 and g3 rules for value 0 are not determined from this trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance P06

#### **g1 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its right neighbor, and its down neighbor (if within bounds).
  - **Evidence**: 
    - **Step 1 (click E)**: Clicked E (0) flipped E, F (right), and H (down).
    - **Step 7 (click G)**: Clicked G (0) flipped G and H (right; down is out of bounds, so no change).
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 6 (click I)**: Clicked I (1) flipped only I.

#### **g2 Rules**
- **When clicked cell is 0**: Flip the clicked cell, its left neighbor, and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 2 (click H)**: Clicked H (0) flipped H, G (left), and F (up-right).
- **When clicked cell is 1**: Flip the clicked cell and its up-right neighbor (if within bounds).
  - **Evidence**: 
    - **Step 3 (click C)**: Clicked C (1) flipped C and B (left; up-right is out of bounds, so only left).
    - **Step 4 (click H)**: Clicked H (1) flipped H and F (up-right).

#### **g3 Rules**
- **When clicked cell is 1**: Flip only the clicked cell.
  - **Evidence**: 
    - **Step 5 (click D)**: Clicked D (1) flipped only D.
- **When clicked cell is 0**: **Unresolved**. No observations in the trajectory where g3 is clicked with value 0.

---

### Application Procedure
- **For g1**: Check the clicked cell's value. If 0, flip self, right, and down neighbors (within bounds). If 1, flip only self.
- **For g2**: Check the clicked cell's value. If 0, flip self, left, and up-right neighbors (within bounds). If 1, flip self and up-right neighbor (within bounds).
- **For g3**: Only observed behavior is flipping the clicked cell when it is 1. No evidence for 0; assume behavior is unknown unless further data is available.

---

### Notes
- **g3's 0 case** is not determined by the provided trajectory. The rule for g3 when clicked is 1 is supported by one example, but this does not confirm it as an "always" rule.
- All other rules are supported by multiple observations across different positions and board states.
</trajectory_skill>

<trajectory_skill id="H19">


# Skill for Instance P06

## Glyph g1
**Observations**:  
- **Trajectory H19, Step 5**: Clicking E (g1) when it was `1` caused E to flip to `0`, and neighbors D (left), F (right), and H (down) flipped.  
  - **Before**: E=1, D=1, F=0, H=1  
  - **After**: E=0, D=0, F=1, H=0  

**Rule**:  
When clicking a `g1` cell with value `1`, flip the clicked cell and its **left, right, and down** neighbors.  

**Application**:  
- For any `g1` cell with value `1`, flip the cell and its immediate left, right, and down neighbors (if within bounds).  
- **Unresolved**: No data for `g1` when clicked is `0`.

---

## Glyph g2
**Observations**:  
- **Trajectory H19, Step 3**: Clicking H (g2) when it was `0` caused H, E (up), and G (left) to flip.  
  - **Before**: H=0, E=0, G=0  
  - **After**: H=1, E=1, G=1  

- **Trajectory H19, Step 6**: Clicking C (g2) when it was `1` caused C, B (left), and D (down-left) to flip.  
  - **Before**: C=1, B=0, D=1  
  - **After**: C=0, B=1, D=0  

**Rule**:  
- **When clicked is `0`**: Flip the clicked cell, its **up**, and **left** neighbors.  
- **When clicked is `1`**: Flip the clicked cell, its **left**, and **down-left** neighbors (if within bounds).  

**Application**:  
- For `g2`, apply the rule based on the clicked cell's original value.  
- **Unresolved**: No data for `g2` when clicked is `0` in some contexts (e.g., right or down neighbors).

---

## Glyph g3
**Observations**:  
- **Trajectory H19, Step 1**: Clicking F (g3) when it was `1` caused F to flip to `0`.  
- **Trajectory H19, Step 2**: Clicking B (g3) when it was `1` caused B to flip to `0`.  

**Rule**:  
- **When clicked is `1`**: Flip the clicked cell.  
- **When clicked is `0`**: **Unresolved** (no observed transitions).  

**Application**:  
- For `g3`, only the `1` case is confirmed. When clicked is `1`, flip the cell.  
- **Unresolved**: No data for `g3` when clicked is `0`.

---

## Summary
- **g1**: Confirmed rule for `1` (flip self, left, right, down).  
- **g2**: Confirmed rules for `0` (flip self, up, left) and `1` (flip self, left, down-left).  
- **g3**: Confirmed rule for `1` (flip self).  
- **Unresolved**: No data for `g3` when clicked is `0`, and limited context for `g2` when clicked is `0` in all neighbor directions.  

**Use with caution**: Apply rules strictly based on observed conditions. Unresolved cases may require further testing.
</trajectory_skill>