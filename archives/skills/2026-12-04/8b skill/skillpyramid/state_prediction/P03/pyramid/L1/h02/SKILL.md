---
name: state-prediction-p03-h02
description: |
  Skill Output with Toggle Cell Value Reuse
---

### Skill Output

#### **Glyph Transition Rules**

**g1 (Button B, H, I):**  
- **Rule:** Clicking triggers the `toggle-cell-value` skill to flip the clicked cell.  
- **Evidence:**  
  - Clicking B (initial 0 → 1), then clicking I (initial 0 → 1) both toggled themselves.  
  - Clicking B again (after being 1 → 0) toggled itself.  
- **Applicability:** Always toggles the clicked cell, regardless of its state.  

**g2 (Button C, F):**  
- **Rule:** Clicking a g2 cell that is **1** triggers the `toggle-cell-value` skill on the cell and manually toggles the **left neighbor**.  
- **Evidence:**  
  - Clicking C (initial 1 → 0) toggled itself and B (from 1 → 0).  
- **Unresolved Cases:**  
  - Behavior when g2 is **0** is unknown (no recorded steps).  

**g3 (Button D, E, G):**  
- **Rule:** Clicking triggers the `toggle-cell-value` skill to flip the clicked cell.  
- **Evidence:**  
  - Clicking G (initial 0 → 1), then D (initial 1 → 0) both toggled themselves.  
- **Applicability:** Always toggles the clicked cell, regardless of its state.  

---

#### **Application Procedure**  
1. **For g1 or g3:**  
   - Clicking triggers the `toggle-cell-value` skill to flip the clicked cell.  
   - Example: Clicking B (g1) invokes `toggle-cell-value` on B.  
2. **For g2 (when 1):**  
   - Clicking triggers the `toggle-cell-value` skill on the cell and manually toggles the **left neighbor**.  
   - Example: Clicking C (g2, 1) invokes `toggle-cell-value` on C and toggles B.  
   - **Note:** If g2 is 0, the rule is **untested** and may differ.  

---

#### **Uncertainties**  
- **g2 (0 state):** No evidence exists to determine the transition rule for g2 when it is 0.  
- **Boundary Effects:** The rules assume adjacency (up/down/left/right), but no steps test edge cells (e.g., A, I, D, G).  

[reuse skill: toggle-cell-value | when: cell is clicked | provides: basic value toggle]
