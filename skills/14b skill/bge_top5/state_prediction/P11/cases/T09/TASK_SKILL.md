<trajectory_skill id="H02">


# Skill for Instance P11

## Glyph g1
**Evidence**: Clicking button F (g1) when it was 1 toggled it to 0 (step 3). No neighbors changed.  
**Rule**: Clicking a g1 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g1 cell will flip its value, with no impact on adjacent cells.

## Glyph g2
**Evidence**: Clicking button E (g2) when it was 0 toggled it to 1 (step 1). Clicking button C (g2) when it was 1 toggled it to 0 (step 4). No neighbors changed.  
**Rule**: Clicking a g2 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g2 cell will flip its value, with no impact on adjacent cells.

## Glyph g3
**Evidence**: Clicking button A (g3) when it was 0 toggled it to 1 (step 2). No neighbors changed.  
**Rule**: Clicking a g3 cell toggles its value (0→1 or 1→0). No neighbors are affected.  
**Application**: Clicking any g3 cell will flip its value, with no impact on adjacent cells.

## Unresolved Cases
- No evidence of neighbor effects for any glyph. All observed transitions involved only the clicked cell.  
- The rules are consistent with toggling the clicked cell, but the problem's mention of potential neighbor interactions remains untested in this trajectory.  

**Citations**:  
- Trajectory H02: Steps 1–4 show toggling of clicked cells (E, A, F, C) with no neighbor changes.  
- Terminal reward 1 confirms the goal was achieved through individual cell toggles.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance P11

#### Glyph g2  
**Rule**: Clicking a `g2` button flips the **clicked cell only**, regardless of its original value (0 or 1).  
**Supporting Evidence**:  
- **Step 1**: Clicking `D` (g2, value 0) changed `D` from 0 to 1.  
- **Step 2**: Clicking `C` (g2, value 1) changed `C` from 1 to 0.  
- **Step 4**: Clicking `D` (g2, value 1) changed `D` from 1 to 0.  
- **Step 5**: Clicking `E` (g2, value 1) changed `E` from 1 to 0.  
**Application**: When a `g2` button is clicked, toggle its own value (0→1 or 1→0) and leave all other cells unchanged.  

---

#### Glyph g3  
**Rule**: Clicking a `g3` button **when it is 1** flips the **clicked cell and its right neighbor** (if the right neighbor exists).  
**Supporting Evidence**:  
- **Step 3**: Clicking `H` (g3, value 1) flipped `H` (1→0) and its right neighbor `I` (0→1).  
- **Step 6**: Clicking `I` (g3, value 1) flipped `I` (1→0) (no right neighbor exists, so only `I` changed).  
**Application**: When a `g3` button is 1, flip itself and its right neighbor (if within bounds). If the button is 0, no evidence is available to determine the rule.  

---

#### Glyph g1  
**Rule**: **Insufficient data** to determine the transition rule.  
**Supporting Evidence**: No recorded attempts in the trajectory involved clicking any `g1` buttons (`B`, `F`, or `G`).  
**Application**: The behavior of `g1` cannot be inferred from the provided observations. Further experimentation is required to determine its rules.  

---

### Notes  
- Rules for `g2` and `g3` are consistent with the observed changes.  
- For `g1`, no observations exist to define its behavior.  
- Rules apply simultaneously using the original board state, clipping at boundaries.  
- This skill is specific to the observed transitions in trajectory `H08`.
</trajectory_skill>

<trajectory_skill id="H09">


# Skill for Instance P11

## Glyph g1
**Rule:** Clicking a g1 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **B** (g1) in state `011101000` (B=1) changed it to `001101000` (B=0).  
- Clicking **G** (g1) in state `001101000` (G=0) changed it to `001101100` (G=1).  
**Application:** When a g1 cell is clicked, toggle its value independently of neighbors.  

---

## Glyph g2
**Rule:** When a g2 button is clicked and its original value is **0**, it flips the clicked cell and its **left neighbor**. If the original value is **1**, the effect is not observed in this trajectory.  
**Evidence:**  
- Clicking **E** (g2) in state `001101100` (E=0) changed it to `001111100` (E=1) and flipped **G** (left neighbor) from 0→1.  
**Application:** If a g2 cell is clicked and was 0, flip both the clicked cell and its left neighbor. For g2 cells with value 1, no observed effect (uncertain).  

---

## Glyph g3
**Rule:** Clicking a g3 button flips the clicked cell (0→1 or 1→0). No neighbors are affected.  
**Evidence:**  
- Clicking **I** (g3) in state `011101001` (I=1) changed it to `011101000` (I=0).  
- Clicking **H** (g3) in state `001111100` (H=0) changed it to `001111110` (H=1).  
**Application:** When a g3 cell is clicked, toggle its value independently of neighbors.  

---

## Unresolved Cases
- **g2** when clicked on a **1**: No observation in this trajectory. The rule may differ, but evidence is insufficient to determine.  
- All other glyphs (g1, g3) show consistent self-flip behavior with no neighbor effects.  

**Cited Trajectory:** H09 (steps 2–5).
</trajectory_skill>

<trajectory_skill id="H16">


# Skill for Instance P11

## Glyph g1 Rules
- **When clicked on 0**: Flip the clicked cell to 1. No neighbors are affected.  
  *Evidence*: Trajectory H16 Step 1 (click G, g1: 0 → 1) and Step 4 (click F, g1: 0 → 1).  
- **When clicked on 1**: No data in this trajectory.  
  *Unresolved*: No observed clicks on g1 when it is 1.

## Glyph g3 Rules
- **When clicked on 0**: Flip the clicked cell to 1 and flip the right neighbor to 0 (if it was 1).  
  *Evidence*: Trajectory H16 Step 3 (click A, g3: 0 → 1; neighbor B: 1 → 0).  
- **When clicked on 1**: Flip the clicked cell to 0. No neighbors are affected.  
  *Evidence*: Trajectory H16 Step 2 (click H, g3: 1 → 0).

## Glyph g2 Rules
- **No observed clicks** in this trajectory.  
  *Unresolved*: No evidence to determine rules for g2. Cannot infer behavior for this glyph.

## Application Procedure
1. **For g1**: If the clicked cell is 0, flip it to 1. If it is 1, no action (rule unknown).  
2. **For g3**:  
   - If the clicked cell is 0: flip it to 1 and flip the right neighbor (if it exists) to 0.  
   - If the clicked cell is 1: flip it to 0.  
3. **For g2**: No rule defined in this context. Avoid using g2 unless additional data is available.  

*Note: Rules are based on observed transitions in trajectory H16. g2 remains untested and unresolved in this instance.*
</trajectory_skill>

<trajectory_skill id="H18">


# Skill for Instance P11

## Glyph g1 Rules
**Evidence:**  
- Clicking g1 (F, G) when it was `0` flipped the cell to `1` and the **down neighbor** (e.g., I when F was clicked). For example, clicking F (0) caused I (0) to become 1.  
- Clicking g1 when it was `1` (e.g., G in step 4) flipped the cell to `0` with **no neighbor changes**.  

**Application:**  
- If the clicked g1 cell is `0`:  
  - Flip the cell to `1`.  
  - Flip the **down neighbor** (if within bounds) based on its original value:  
    - If neighbor was `0`, it becomes `1`.  
    - If neighbor was `1`, behavior is **untested**.  
- If the clicked g1 cell is `1`:  
  - Flip the cell to `0`.  
  - No neighbor changes.  

**Unresolved:** Neighbor behavior for g1 when clicked on `0` and neighbor is `1` is **untested**.

---

## Glyph g2 Rules  
**Evidence:**  
- Clicking g2 (C, D, E) when it was `0` flipped the cell to `1` with **no neighbor changes** (e.g., D in step 1, E in step 4).  

**Application:**  
- If the clicked g2 cell is `0`:  
  - Flip the cell to `1`.  
  - No neighbor changes.  
- If the clicked g2 cell is `1`:  
  - **No evidence** in this trajectory. Behavior is **unknown**.  

**Unresolved:** Effect of clicking g2 when the cell is `1` is **untested**.

---

## Glyph g3 Rules  
**Evidence:**  
- **No clicks** on g3 (A, H, I) in this trajectory.  

**Application:**  
- **No evidence** to determine rules for g3. Behavior is **unknown**.  

**Unresolved:** All rules for g3 are **untested**.  

---

### Summary  
- **g1** rules are partially confirmed (clicking `0` affects down neighbor; clicking `1` affects only self).  
- **g2** rules are confirmed only for `0` (no neighbor changes).  
- **g3** has **no data** from this trajectory.  
- Apply rules using original board state and clip at boundaries. Do not assume untested conditions.
</trajectory_skill>