

# Synthesized Skill for Instance P04

## **Application Procedure**
To predict the board state after a new click:
1. **Identify the glyph** of the clicked button (g1, g2, or g3).
2. **Check the clicked cell's state** (0 or 1) before the click.
3. **Apply the glyph's rule**:
   - **g1**: Toggle the clicked cell's state (0 ↔ 1). **No changes to neighbors**.
   - **g2**: 
     - If the cell is **0**, toggle it and the cell to the **right** (if within bounds). 
     - If the cell is **1**, toggle it **only**. 
   - **g3**: 
     - If the cell is **1**, toggle it and its **adjacent cells** (up, down, left, right). 
     - If the cell is **0**, toggle it **only**. 
4. **Apply changes simultaneously** using the original board state.
5. **Clip at boundaries** and ignore out-of-bounds cells.

---

## **Supported Rules**
- **g1**: Always toggles the clicked cell (0 ↔ 1). No neighbor changes.  
- **g2**: 
  - Toggles the cell and its right neighbor if the cell is **1**.  
  - Toggles only the cell if the cell is **0**.  
- **g3**: 
  - Toggles the cell and adjacent cells (up, down, left, right) if the cell is **1**.  
  - Toggles only the cell if the cell is **0**.  

---

## **Unresolved Cases**
- **g2**: Conflicting evidence exists for behavior when the cell is **0** (some sources say it toggles the cell and right neighbor, others say only the cell).  
- **g3**: Conflicting evidence exists for behavior when the cell is **0** (some sources say it toggles the cell only, others say it toggles the cell and adjacent cells).  
- **Boundary Effects**: Rules for edge cells (e.g., g2 on the rightmost column) are not fully tested.  

---

## **Terminal Reward**
- **1** if the final board matches the goal (`100110001`).  
- **0** otherwise.  

---

## **Notes**
- All transitions are applied **simultaneously** using the original board state.  
- **g3** behavior when the cell is **0** is unverified and may vary based on the trajectory.  
- **g2** behavior when the cell is **0** is ambiguous and requires further validation.  

This skill synthesizes the most consistent rules from the sources, while acknowledging unresolved cases based on conflicting evidence.