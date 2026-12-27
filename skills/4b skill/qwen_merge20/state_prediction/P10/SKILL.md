

# Skill: State-Transition Rules for Glyphs g1, g2, and g3 in Instance P10

## **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph and the clicked cell's value.  
4. **Update the board** simultaneously using the original state, applying changes to the clicked cell and its neighbors as per the rules.  

---

## **Glyph g1**  
- **Rule**:  
  - **Flips** the clicked cell (0 ↔ 1).  
  - **No neighbors are affected**.  
- **Evidence**:  
  - Clicking `B`, `D`, or `H` (g1) toggles the cell value without affecting neighbors.  
  - All observed g1 clicks result in a flip with no neighbor changes.  

---

## **Glyph g2**  
- **Rule**:  
  - **Flips** the clicked cell (0 ↔ 1).  
  - **No neighbors are affected**.  
- **Evidence**:  
  - Clicking `E`, `F`, or `G` (g2) toggles the cell value without altering neighbors.  
  - No observed interactions with neighbors for g2.  

---

## **Glyph g3**  
- **Rule**:  
  - **Flips** the clicked cell (0 ↔ 1).  
  - **If the cell is 1**, the **left neighbor** is flipped if it is 1.  
  - **If the cell is 0**, no neighbor changes.  
- **Evidence**:  
  - Clicking `A` (g3, 1) flips to 0 and affects the left neighbor `B` (1 → 0).  
  - Clicking `I` (g3, 1) flips to 0 and affects the left neighbor `H` (1 → 0).  
  - Clicking `C` (g3, 1) flips to 0, but the left neighbor `B` (1) remains 1 (contradiction).  
  - Clicking `C` (g3, 0) flips to 1 and affects the left neighbor `B` (0 → 1).  
- **Uncertainty**:  
  - The rule for g3 is inconsistent in some cases (e.g., `C` and `B` in step 3).  
  - The effect on neighbors may depend on the cell's position or unobserved factors.  

---

## **Neighbor Handling**  
- **Boundary Cases**:  
  - If a neighbor is out of bounds, it is **clipped** (unchanged).  
  - If the stencil specifies no neighbors (e.g., "self"), no changes occur.  
- **Neighbor Table**:  
  - Use `neighbor_table_00_01_10_11` for (clicked, neighbor) pairs to determine the final neighbor value.  

---

## **Terminal Reward**  
- **1**: If the final board matches the goal ("010101101").  
- **0**: Otherwise.  

---

## **Unresolved Cases**  
- **g3**: Inconsistent behavior observed (e.g., `C` and `B` in step 3). Further observations are needed to confirm neighbor rules.  
- **g1/g2**: No evidence of neighbor interactions, but the problem states that same-glyph clicks may differ based on the cell's value. This remains untested.  

---

## **Notes**  
- This skill is derived from the observed trajectory and applies to the given instance.  
- Rules for g3 are based on partial evidence and may require further testing for edge cases.  
- The rules apply independently of the goal and remaining clicks.