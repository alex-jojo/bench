<trajectory_skill id="H07">


### Skill for Instance P08

#### Glyph g1
**Evidence**:  
- **Click E (g1, value 1)**: Flips E to 0 (only self).  
- **Click B (g1, value 0)**: Flips B to 1 and E (down neighbor) from 0 to 1.  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- If the clicked cell is **0**, flip **the clicked cell and its down neighbor** (if within bounds).  

**Application**:  
- For any g1 cell, check its value before clicking.  
  - If **1**, flip it.  
  - If **0**, flip it and the cell directly below (e.g., B → E, C → F, G → H, etc.).  

---

#### Glyph g2  
**Evidence**:  
- **Click D (g2, value 1)**: Flips D to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g2 clicked on **0**.  

**Application**:  
- For any g2 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

#### Glyph g3  
**Evidence**:  
- **Click F (g3, value 1)**: Flips F to 0 (only self).  
- **Click A (g3, value 1)**: Flips A to 0 (only self).  

**Rule**:  
- If the clicked cell is **1**, flip **only the clicked cell**.  
- **Uncertainty**: No observed data for g3 clicked on **0**.  

**Application**:  
- For any g3 cell, if it is **1**, flip it.  
- If clicked on **0**, the effect is **untested** and **unknown**.  

---

### Summary  
- **g1** has a clear rule for both 0 and 1.  
- **g2** and **g3** only have observed behavior for **1** (flip self). Their behavior for **0** remains **untested** and requires further data.  
- All changes occur **simultaneously** using the original board state.  
- **No chained clicks** or boundary clipping beyond the grid is triggered.  

**Trajectory H07** confirms the g1 rule and partial rules for g2/g3. Unresolved cases (g2/g3 on 0) are marked as untested.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P08

#### Glyph g1
- **Observations**: Clicking **E** (g1, value 0) in step 3 flipped only **E** from 0 to 1. No evidence for g1 clicked when value is 1.
- **Rule**: When a g1 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g1 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g2
- **Observations**: Clicking **C** (g2, value 0) in step 1 and **G** (g2, value 0) in step 5 flipped only themselves to **1**. No evidence for g2 clicked when value is 1.
- **Rule**: When a g2 cell is clicked and its value is **0**, it flips to **1**. No observed behavior when value is **1**.
- **Application**: If a g2 cell is clicked and is **0**, flip it to **1**. If it is **1**, the effect is **unknown** (no evidence provided).

#### Glyph g3
- **Observations**:
  - Clicking **F** (g3, value 0) in step 2 flipped only **F** to **1**.
  - Clicking **H** (g3, value 1) in step 4 flipped **H** and **I** (right neighbor) to **0**.
  - Clicking **A** (g3, value 1) in step 6 flipped **A** and **B** (right neighbor) to **0**.
- **Rule**: When a g3 cell is clicked:
  - If its value is **0**, flip it to **1**.
  - If its value is **1**, flip it to **0** and also flip its **right neighbor** (if within bounds) to **1 - original value**.
- **Application**: Clicking a g3 cell toggles its value. If it was **1**, also toggle its **right neighbor** (e.g., **B** for **A**, **I** for **H**). If the right neighbor is out of bounds, only the cell itself is flipped.

---

### Notes
- The rules for **g1** and **g2** are **incomplete** due to lack of evidence for when the clicked cell is **1**.
- The rule for **g3** is **fully supported** by the observed transitions, including boundary handling (e.g., no right neighbor for **I**).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance P08

#### Glyph g1  
**Rule**: When clicked **0**, flip the clicked cell and the **cell below** (if it exists).  
**Evidence**:  
- In trajectory H09, clicking **B** (g1, value 0) flipped **B** and **E** (cell below).  
- No evidence for when clicked **1** (no such step in the trajectory).  

**Application**:  
- Click a g1 cell. If its value is **0**, flip itself and the cell directly below. If the cell below is out of bounds, only flip the clicked cell.  

---

#### Glyph g2  
**Rule**: When clicked **0**, flip the clicked cell only.  
**Evidence**:  
- In trajectory H09, clicking **G** (g2, value 0) flipped **G** only.  
- Clicking **C** (g2, value 0) also flipped **C** only.  
- No evidence for when clicked **1** (no such step in the trajectory).  

**Application**:  
- Click a g2 cell. If its value is **0**, flip it. If the value is **1**, the effect is **unknown** (no observed data).  

---

#### Glyph g3  
**Rule**: When clicked **0**, flip the clicked cell and the **cell to the right** (if it exists). When clicked **1**, flip the clicked cell only.  
**Evidence**:  
- Clicking **A** (g3, 0) flipped **A** and **B** (right neighbor).  
- Clicking **H** (g3, 0) flipped **H** and **I** (right neighbor).  
- Clicking **H** (g3, 1) flipped **H** only.  

**Application**:  
- Click a g3 cell. If its value is **0**, flip itself and the cell to the right (if within bounds). If its value is **1**, flip only the clicked cell.  

---

### Unresolved Cases  
- **g1 and g2** when clicked **1**: No observed transitions in the provided trajectory.  
- **g3** when clicked **1** is confirmed, but **g1** and **g2** require further data for complete rules.  

This skill applies to all boards with the same glyph rules, assuming the environment behaves consistently.
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P08

## Glyph g1 Rules
**Observations:**  
- Clicking **g1** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **I** (g1, value 0) in state `001011100` → `001011101`.  
- Clicking **g1** when the cell is **1** flips the clicked cell and its **down neighbor**.  
  *Example:* Clicking **E** (g1, value 1) in state `001011101` → `001001111` (E and H flipped).  

**Application:**  
When clicking a **g1** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, flip it and the cell directly **below** (if within bounds).  

---

## Glyph g2 Rules  
**Observations:**  
- Clicking **g2** when the cell is **0** flips only the clicked cell.  
  *Example:* Clicking **C** (g2, value 0) in state `100011110` → `001011110` (later steps show only C changed).  

**Unresolved Cases:**  
- No observed clicks on **g2** with value **1**. The effect of clicking a **g1** or **g2** cell with value **1** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g2** cell:  
- If the cell is **0**, flip it.  
- If the cell is **1**, **unknown** effect (no evidence).  

---

## Glyph g3 Rules  
**Observations:**  
- Clicking **g3** when the cell is **1** flips only the clicked cell.  
  *Examples:*  
  - Clicking **H** (g3, value 1) in state `100011110` → `100011100`.  
  - Clicking **A** (g3, value 1) in state `100011100` → `000011100`.  

**Unresolved Cases:**  
- No observed clicks on **g3** with value **0**. The effect of clicking a **g3** cell with value **0** is **not confirmed** by the trajectory.  

**Application:**  
When clicking a **g3** cell:  
- If the cell is **1**, flip it.  
- If the cell is **0**, **unknown** effect (no evidence).  

---

## Summary  
- **g1** has **confirmed** rules for both 0 and 1.  
- **g2** and **g3** have **confirmed** rules only for value 0.  
- **g2** and **g3** rules for value 1 are **untested** in this trajectory.  
- Always apply rules **simultaneously** using the **original board state**.  
- **Clip at board boundaries** (e.g., no out-of-bounds neighbors).  

**Trajectory Evidence:** H16 (steps 1–5).
</trajectory_skill>

<trajectory_skill id="H17">


# Skill for Instance P08

## Glyph g1
**Evidence**:  
- **Trajectory H17, Step 4**: Clicking **B** (glyph g1) when its value was **0** caused **B**, **E**, and **H** to flip from **0→1**.  
- **Observation**: The clicked cell (B) and all cells directly below it in the same column (E, H) changed.  

**Rule**:  
When **g1** is clicked on a **0**, the **clicked cell** and **all cells below it in the same column** flip (0→1 or 1→0).  

**Application**:  
- Identify the clicked cell's column.  
- Flip the clicked cell and every cell below it in the column.  
- **Uncertainty**: No evidence for when **g1** is clicked on **1**.  

---

## Glyph g2
**Evidence**:  
- **Trajectory H17, Steps 1 and 3**: Clicking **D** (glyph g2) toggled its value from **1→0** (Step 1) and **0→1** (Step 3).  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g2** is clicked, the **clicked cell** flips (0→1 or 1→0). Neighbors are unaffected.  

**Application**:  
- Flip the clicked cell alone.  
- **Uncertainty**: No evidence for interactions with other glyphs or edge cases.  

---

## Glyph g3
**Evidence**:  
- **Trajectory H17, Step 2**: Clicking **A** (glyph g3) when its value was **0** caused **A** to flip from **0→1**.  
- **Observation**: Only the clicked cell changed; no neighbors were affected.  

**Rule**:  
When **g3** is clicked on a **0**, the **clicked cell** flips (0→1).  

**Application**:  
- Flip the clicked cell only.  
- **Uncertainty**: No evidence for when **g3** is clicked on **1**.  

---

### Notes on Unresolved Cases
- **g1** and **g3** rules are only confirmed for **0**-valued clicks. Their behavior on **1**-valued clicks is untested in this trajectory.  
- **g2** has consistent behavior across all observed clicks.  
- All changes are applied simultaneously using the original board state.
</trajectory_skill>