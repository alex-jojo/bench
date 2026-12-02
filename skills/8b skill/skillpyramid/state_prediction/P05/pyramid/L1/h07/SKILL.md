---
name: state-prediction-p05-h07
description: |
  Skill for Glyph Transitions in P05 with g2 toggle delegation
---

# Skill for Glyph Transitions in P05

## Glyph Transition Rules

### **g1**  
**Rule:**  
- **If the cell is 0:** Toggle itself and the cell **below** (if it exists).  
- **If the cell is 1:** Toggle the cell **to the right** (if it exists).  

**Evidence:**  
- **First click (F, g1, 0):** F (row 2, column 3) toggles itself and I (row 3, column 3).  
- **Fifth click (B, g1, 1):** B (row 1, column 2) toggles C (row 1, column 3).  

**Application:**  
For any g1 cell, check its state before clicking. If 0, toggle itself and the cell below; if 1, toggle the cell to the right.  

---

### **g2**  
[reuse skill: state-prediction-p05-g2-toggle | when: g2 cell clicked | provides: toggles g2 cell regardless of state]  
**Rule:**  
- **Regardless of state (0 or 1):** Toggle the cell itself.  

**Evidence:**  
- **Second click (A, g2, 1):** A (row 1, column 1) toggles itself (A) and B (row 1, column 2).  
- **Sixth click (C, g2, 1):** C (row 1, column 3) toggles itself (C).  

**Application:**  
For any g2 cell, check its state before clicking. The g2-toggle skill will handle the toggle operation.  

---

### **g3**  
**Rule:**  
- **If the cell is 0:** Toggle itself and the cell **to the right** (if it exists).  
- **If the cell is 1:** Toggle itself.  

**Evidence:**  
- **Third click (I, g3, 1):** I (row 3, column 3) toggles itself.  
- **Seventh click (D, g3, 0):** D (row 2, column 1) toggles itself and E (row 2, column 2).  

**Application:**  
For any g3 cell, check its state before clicking. If 0, toggle itself and the cell to the right; if 1, toggle itself.  

---

## Unresolved Cases  
- **g2 Rule Ambiguity:** The rule for g2 when the cell is 0 (toggle left/right) is inferred from limited data. Further steps involving g2 in state 0 are needed to confirm.  
- **Boundary Behavior:** Rules assume cells exist in the direction specified (e.g., no toggle for edge cells).  

## Application Procedure  
1. **Identify the glyph** of the clicked cell (e.g., g1, g2, g3).  
2. **Check the cell's state** (0 or 1) before clicking.  
3. **Apply the corresponding rule** based on the glyph and state:  
   - **g1:** Toggle self + below (if 0), or right (if 1).  
   - **g2:** [reuse skill: state-prediction-p05-g2-toggle]  
   - **g3:** Toggle self + right (if 0), or self (if 1).  
4. **Simultaneously update all affected cells** using the original board state.  

This skill is derived from the trajectory H07 and applies to all boards in the same instance.
