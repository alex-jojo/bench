

### Skill: Transition Rules for Glyphs g1, g2, g3

---

#### **Glyph g1**  
**Rule:**  
- **Always flips the clicked cell itself.**  
  - Regardless of whether the clicked cell is 0 or 1, clicking it toggles its state.  
  - **No effect on neighbors.**  

**Evidence:**  
- Trajectory **H07**: Clicking **D** (g1, 0) → D flips from 0 → 1.  
- Trajectory **H15**: Clicking **G** (g1, 1) → G flips from 1 → 0.  
- Trajectory **H09**: Clicking **I** (g1, 0) → I flips from 0 → 1.  

---

#### **Glyph g2**  
**Rule:**  
- **Flips the clicked cell itself.**  
  - If the clicked cell was **1**, it also **flips the cell to the right (east)**.  
  - If the clicked cell was **0**, only itself is flipped.  

**Evidence:**  
- Trajectory **H01**: Clicking **H** (g2, 1) → H flips from 1 → 0, and **I** (right neighbor) flips from 0 → 1.  
- Trajectory **H04**: Clicking **B** (g2, 1) → B flips from 1 → 0, and **C** (right neighbor) flips from 0 → 1.  
- Trajectory **H05**: Clicking **F** (g2, 0) → F flips from 0 → 1, no neighbor changes.  

---

#### **Glyph g3**  
**Rule:**  
- **Flips the clicked cell itself.**  
  - If the clicked cell was **1**, it also **flips the cell to the left (west)** and **right (east)**.  
  - If the clicked cell was **0**, only itself is flipped.  

**Evidence:**  
- Trajectory **H03**: Clicking **E** (g3, 1) → E flips from 1 → 0, and **D** (left neighbor) flips from 1 → 0.  
- Trajectory **H13**: Clicking **E** (g3, 1) → E flips from 1 → 0, and **D** (left) and **F** (right) flip from 1 → 0.  
- Trajectory **H09**: Clicking **C** (g3, 0) → C flips from 0 → 1, and **B** (left) and **D** (down) flip from 0 → 1.  

---

### **Application Procedure**  
1. **Identify the glyph** of the clicked cell (e.g., A, B, etc.) and its current state (0 or 1).  
2. **Apply the rule for the glyph:**  
   - For **g1**: Toggle the clicked cell.  
   - For **g2**:  
     - Toggle the clicked cell.  
     - If the clicked cell was 1, toggle the cell to the right (east).  
   - For **g3**:  
     - Toggle the clicked cell.  
     - If the clicked cell was 1, toggle the cell to the left (west) and right (east).  
3. **Handle edge cases:**  
   - If the clicked cell is on the left edge (no left neighbor), skip the west flip.  
   - If the clicked cell is on the right edge (no right neighbor), skip the east flip.  
4. **Update the board** simultaneously using the original state before the click.  

---

### **Unresolved Cases**  
- **Edge behavior for g3**: In some cases (e.g., H03), only the left neighbor flips, while in others (e.g., H13), both left and right neighbors flip. This may depend on the cell's position or other unobserved factors.  
- **g3's rule for 0 state**: All examples with g3 clicked as 0 only flip the cell itself, but further testing is needed to confirm consistency.  

---

### **Example Prediction**  
**Scenario**: New board with state `000000000` (all 0s). Click **E** (g3, 0).  
**Result**:  
- **E** flips from 0 → 1.  
- No neighbors flip (since g3's rule for 0 only affects itself).  
**Final State**: `000010000`.  

This skill applies to all boards and goals within the same instance, leveraging the inferred rules.