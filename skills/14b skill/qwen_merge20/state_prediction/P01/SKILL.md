

# Synthesized Skill for Instance P01

## **Glyph Transition Rules**

### **g1**
- **Rule**: Clicking a **g1** cell toggles its value (0 ↔ 1) **regardless of its original value**.  
- **Neighbor Effect**: **No changes to neighbors**.  
- **Evidence**:  
  - Clicking A (g1, 1 → 0), H (g1, 0 → 1), and I (g1, 0 → 1) toggled only the clicked cell (H01, H02, H06, H12, H13, H16, H19).  
- **Unresolved**: No evidence for neighbor effects under any condition.  

---

### **g2**
- **Rule**:  
  - If the **original value is 0**: Toggle the clicked cell only.  
  - If the **original value is 1**: Toggle the clicked cell and its **right neighbor** (if within bounds).  
- **Neighbor Effect**:  
  - Right neighbor is affected **only if the clicked cell was 1**.  
- **Evidence**:  
  - Clicking E (g2, 1 → 0) flipped E and F (right neighbor).  
  - Clicking G (g2, 0 → 1) toggled only G (H19, H14).  
- **Unresolved**: No observations of g2 cells being clicked when their value is **0** (H04, H05, H07).  

---

### **g3**
- **Rule**:  
  - If the **original value is 0**: Toggle the clicked cell only.  
  - If the **original value is 1**: Toggle the clicked cell and its **left neighbor** (if within bounds).  
- **Neighbor Effect**:  
  - Left neighbor is affected **only if the clicked cell was 1**.  
- **Evidence**:  
  - Clicking B (g3, 1 → 0) flipped B and A (left neighbor).  
  - Clicking D (g3, 1 → 0) toggled only D (no left neighbor).  
- **Unresolved**: No observations of g3 cells being clicked when their value is **0** (H03, H07, H16).  

---

## **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph and value:  
   - **g1**: Toggle the clicked cell only.  
   - **g2**:  
     - If 0: Toggle only the clicked cell.  
     - If 1: Toggle the clicked cell and its **right neighbor** (if exists).  
   - **g3**:  
     - If 0: Toggle only the clicked cell.  
     - If 1: Toggle the clicked cell and its **left neighbor** (if exists).  
4. **Clip changes at board boundaries**:  
   - Ignore out-of-bounds neighbors (e.g., no left neighbor for column 1, no right neighbor for column 3).  
5. **Apply all changes simultaneously** using the **original board state**.  

---

## **Unresolved Cases**

- **g2 (0)**: No evidence of behavior when clicked with value 0 (H04, H05, H07).  
- **g3 (0)**: No evidence of behavior when clicked with value 0 (H03, H07, H16).  
- **g2 (1)**: Behavior confirmed for right neighbor (H19), but untested for edge cases (e.g., column 3).  
- **g3 (1)**: Behavior confirmed for left neighbor (H03, H07), but untested for edge cases (e.g., column 1).  

---

## **Notes**

- **No chained effects**: Changes are applied **simultaneously** using the original board state.  
- **Goal independence**: Rules apply regardless of the goal or remaining clicks.  
- **Terminal Reward**: 1 if the final board matches the goal, 0 otherwise.  

This skill synthesizes consistent rules across 20 sources, prioritizing majority-supported transitions and explicitly noting unresolved cases.