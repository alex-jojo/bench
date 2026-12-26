<trajectory_skill id="H03">


# Skill for Instance P08

## Glyph g1
**Rule:** Clicking a `g1` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 4: Clicked `I` (g1, value 0) → flipped to 1.  
- Trajectory H03, step 7: Clicked `I` (g1, value 1) → flipped to 0.  
**Application:** When a `g1` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g2
**Rule:** Clicking a `g2` button flips the clicked cell (0→1 or 1→0).  
**Evidence:**  
- Trajectory H03, step 2: Clicked `G` (g2, value 1) → flipped to 0.  
- Trajectory H03, step 5: Clicked `C` (g2, value 0) → flipped to 1.  
- Trajectory H03, step 6: Clicked `D` (g2, value 0) → flipped to 1.  
**Application:** When a `g2` button is clicked, its value is inverted regardless of its original state.  

---

## Glyph g3
**Rule:** Clicking a `g3` button flips the clicked cell **only if it is 1** (1→0). The effect when clicked on 0 is **not observed** in this trajectory.  
**Evidence:**  
- Trajectory H03, step 1: Clicked `F` (g3, value 1) → flipped to 0.  
- Trajectory H03, step 3: Clicked `A` (g3, value 1) → flipped to 0.  
**Uncertainty:** No observations exist for `g3` buttons clicked on 0. The rule for 0 is **unresolved**.  

---

## Summary of Applicability
- **g1** and **g2** rules are fully supported by observed transitions.  
- **g3** rule applies only to 1s in the observed data; behavior for 0s is unknown.  
- All changes occur **simultaneously** using the original board state. Neighboring cells are **not affected** in the observed steps for all glyphs.  

**Note:** This skill is based on the provided trajectory (H03). Unobserved cases (e.g., `g3` on 0) require further testing.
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