

### Skill: State-Transition Rules for Glyphs g1, g2, and g3

**Overview:**  
Each glyph (g1, g2, g3) has a transition rule that toggles the value of the clicked cell when pressed. The rule applies independently of the cell's initial state (0 or 1) and does not affect neighboring cells. The transition is applied simultaneously across the board, and the rule is consistent for all buttons with the same glyph.

---

### **Glyph g1 (Buttons: A, H, I)**  
**Rule:**  
Clicking a g1 button toggles the value of the clicked cell.  
- **Example:**  
  - Clicking H (initial value 0) → 1.  
  - Clicking A (initial value 1) → 0.  
  - Clicking I (initial value 1) → 0.  

**Supporting Evidence:**  
- **Trajectory H01:** Clicking H (g1) changes from 0 → 1.  
- **Trajectory H02:** Clicking H (g1) changes from 1 → 0.  
- **Trajectory H07:** Clicking H (g1) changes from 0 → 1.  
- **Trajectory H08:** Clicking I (g1) changes from 1 → 0.  

---

### **Glyph g2 (Buttons: E, F, G)**  
**Rule:**  
Clicking a g2 button toggles the value of the clicked cell.  
- **Example:**  
  - Clicking E (initial value 1) → 0.  
  - Clicking F (initial value 0) → 1.  
  - Clicking G (initial value 0) → 1.  

**Supporting Evidence:**  
- **Trajectory H01:** Clicking E (g2) changes from 1 → 0.  
- **Trajectory H02:** Clicking E (g2) changes from 0 → 1.  
- **Trajectory H07:** Clicking G (g2) changes from 1 → 0.  
- **Trajectory H08:** Clicking E (g2) changes from 0 → 1.  

---

### **Glyph g3 (Buttons: B, C, D)**  
**Rule:**  
Clicking a g3 button toggles the value of the clicked cell.  
- **Example:**  
  - Clicking B (initial value 1) → 0.  
  - Clicking C (initial value 1) → 0.  
  - Clicking D (initial value 1) → 0.  

**Supporting Evidence:**  
- **Trajectory H01:** Clicking B (g3) changes from 1 → 0.  
- **Trajectory H02:** Clicking B (g3) changes from 0 → 1.  
- **Trajectory H03:** Clicking C (g3) changes from 1 → 0.  
- **Trajectory H08:** Clicking D (g3) changes from 1 → 0.  

---

### **Application Procedure**  
1. **Identify the glyph of the clicked button** (g1, g2, or g3).  
2. **Check the current value of the clicked cell** (0 or 1).  
3. **Toggle the value of the clicked cell** (0 → 1 or 1 → 0).  
4. **Apply the change simultaneously to the board** (no other cells are modified).  
5. **Repeat for subsequent clicks** until the goal is achieved or the click budget is exhausted.  

---

### **Unresolved Cases**  
- The problem statement mentions that "clicking a 0 can affect neighboring cells differently from clicking a 1," but no evidence in the trajectories supports this. All transitions observed in the training data involve only the clicked cell being toggled.  
- The rules are consistent across all glyphs and do not depend on the cell's initial state or neighboring cells.  

**Final Note:** The rules are derived from the observed toggling behavior of all glyphs in the provided trajectories. No evidence supports interactions with neighboring cells.