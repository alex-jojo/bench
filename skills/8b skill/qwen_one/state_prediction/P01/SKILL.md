

# Skill: Board Transition Rules for Glyphs g1, g2, and g3

## **Glyph g1 (Buttons: A, H, I)**
- **Rule**: Clicking a g1 button **toggles the clicked cell**.  
  - **Evidence**:  
    - **H01**: Clicking H (g1) changed H from 0 → 1.  
    - **H07**: Clicking H (g1) changed H from 1 → 0.  
    - **H09**: Clicking I (g1) changed I from 0 → 1.  
    - **H10**: Clicking I (g1) changed I from 0 → 1.  
    - **H15**: Clicking A (g1) changed A from 1 → 0.  
    - **H17**: Clicking A (g1) changed A from 0 → 1.  
  - **Application**: Clicking a g1 button flips its value (0 ↔ 1) without affecting neighbors.  

---

## **Glyph g2 (Buttons: E, F, G)**
- **Rule**: Clicking a g2 button **toggles the clicked cell**.  
  - **Evidence**:  
    - **H05**: Clicking F (g2) changed F from 1 → 0.  
    - **H08**: Clicking E (g2) changed E from 0 → 1.  
    - **H12**: Clicking E (g2) changed E from 0 → 1.  
    - **H13**: Clicking E (g2) changed E from 0 → 1.  
    - **H15**: Clicking E (g2) changed E from 1 → 0.  
  - **Application**: Clicking a g2 button flips its value (0 ↔ 1) without affecting neighbors.  

---

## **Glyph g3 (Buttons: B, C, D)**
- **Rule**: Clicking a g3 button **toggles the clicked cell** and **the cell two rows down** (if it exists).  
  - **Evidence**:  
    - **H02**: Clicking B (g3) changed B (0 → 0) and H (1 → 0).  
    - **H03**: Clicking D (g3) changed D (1 → 0) and no other cells.  
    - **H19**: Clicking B (g3) changed B (0 → 1) and no other cells.  
    - **H06**: Clicking D (g3) changed D (1 → 0) and no other cells.  
  - **Application**:  
    - If the clicked cell is **0**, toggle itself and the cell two rows down.  
    - If the clicked cell is **1**, toggle itself only.  
    - **Boundary Case**: If the clicked cell is at the bottom row (row 3), the "two rows down" neighbor does not exist and is ignored.  

---

## **Application Procedure**
1. **For g1/g2**:  
   - Clicking the button toggles its value (0 ↔ 1).  
   - No changes to neighbors.  

2. **For g3**:  
   - Clicking the button toggles its value.  
   - If the cell is **0**, toggle the cell two rows down (if it exists).  
   - If the cell is **1**, no additional changes.  

**Unresolved Cases**:  
- Inconsistent behavior for g3 (e.g., H02 vs. H03). Further examples are needed to confirm the exact neighbor stencil for g3.  

**Example Prediction**:  
If a new board has a g3 button (e.g., D) with value 1, clicking it would toggle D to 0. If D is 0, clicking it would toggle D to 1 and the cell two rows down (G) to 1.