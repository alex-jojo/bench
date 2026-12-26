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

<trajectory_skill id="H14">


### Skill for Instance P08

#### Glyph g1
**Evidence**: 
- Clicking E (g1, value 1) toggled it to 0 (H14, step 1).
- Clicking B (g1, value 0) toggled it to 1 (H14, step 6).
- Clicking I (g1, value 1) toggled it to 0 (H14, step 5).

**Rule**: 
When a cell with glyph **g1** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbors are affected in the observed steps. This applies regardless of the clicked cell’s original value.

---

#### Glyph g2
**Evidence**: 
- Clicking G (g2, value 1) toggled it to 0 (H14, step 2).
- Clicking C (g2, value 1) toggled it to 0 (H14, step 3).

**Rule**: 
When a cell with glyph **g2** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

#### Glyph g3
**Evidence**: 
- Clicking F (g3, value 0) toggled it to 1 (H14, step 4).
- Clicking A (g3, value 0) toggled it to 1 (H14, step 7).

**Rule**: 
When a cell with glyph **g3** is clicked, it **flips its own value** (0 → 1 or 1 → 0). No neighbor changes are observed in the trajectory. This applies regardless of the original value.

---

### Application Procedure
To predict the board after a click:
1. Identify the glyph of the clicked cell.
2. Toggle the clicked cell’s value (0 → 1 or 1 → 0).
3. Leave all other cells unchanged, even if they are neighbors of the clicked cell.

**Unresolved Cases**: 
- The rules do not involve neighbor changes in the observed trajectory. The problem statement mentions that neighbor effects may depend on the clicked cell’s original value (0 or 1), but no such effects were observed in the provided data. Thus, the possibility of neighbor changes remains untested.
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

<trajectory_skill id="H19">


### Skill: State-Transition Rules for Glyphs in Instance P08

#### **Glyph g1**  
**Evidence**: No clicks on g1 (buttons B, E, I) were recorded in the trajectory.  
**Supported Rule**: No observations are available to determine the transition rule for g1.  
**Unresolved Cases**: The rule for g1 remains unknown based on this trajectory. Further data is required to infer its behavior.

---

#### **Glyph g2**  
**Evidence**: One observed click on **C** (g2, original value 1) flipped it to 0. No other clicks on g2 were recorded.  
**Supported Rule**: When a g2 cell is clicked and its original value is 1, it flips to 0.  
**Unresolved Cases**: The effect of clicking a g2 cell with original value 0 is unknown. No data exists for this scenario in the provided trajectory.

---

#### **Glyph g3**  
**Evidence**: Four observed clicks on g3 (buttons A, F, A again):  
- Clicking **F** (original value 1) flipped it to 0.  
- Clicking **A** (original value 0) flipped it to 1.  
- Clicking **A** again (original value 1) flipped it to 0.  
**Supported Rule**: When a g3 cell is clicked, it flips its value (0 ↔ 1). No neighboring cells are affected.  
**Unresolved Cases**: None. The rule is fully supported by the observed transitions.

---

### **Application Procedure**  
- **For g3**: Flip the clicked cell’s value (0 ↔ 1). Apply this change simultaneously using the original board state.  
- **For g2**: If the clicked g2 cell is 1, flip it to 0. If it is 0, the effect is unknown.  
- **For g1**: No rule is defined. Avoid making assumptions about g1 transitions without additional data.  

**Trajectory Cited**: H19 (steps 1–4).  
**Uncertainty**: Rules for g1 and g2 (when clicked on 0) are unresolved.
</trajectory_skill>