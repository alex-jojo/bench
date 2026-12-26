

# Skill for Instance P05: Glyph Transition Rules

---

## **Glyph g1 (Buttons B, F, H)**

### **Rule**  
When a **g1** cell is clicked:  
- **If the original value is 1**: Flip the **clicked cell** and its **down neighbor** (if within bounds).  
- **If the original value is 0**: Flip the **clicked cell only**.  

### **Evidence**  
- **Consistent Observations**:  
  - Clicking **B (g1, 1)** flipped **B** and **E** (down neighbor).  
  - Clicking **F (g1, 1)** flipped **F** and **I** (down neighbor).  
  - Clicking **H (g1, 0)** flipped **H** only.  
- **Conflicting Observations**:  
  - In **H17, Step 3**, clicking **F (g1, 0)** also flipped **E** (left neighbor), suggesting potential additional effects.  

### **Application**  
1. Identify the clicked **g1** cell and its original value.  
2. If **1**: Flip the cell and its **down neighbor** (row+1, same column).  
3. If **0**: Flip the cell only.  
4. **Clip at boundaries** (e.g., no effect if the down neighbor is out of bounds).  

### **Unresolved Cases**  
- **g1 clicked on 0**: Inconsistent behavior (e.g., flipping left neighbor in **H17**).  
- **g1 clicked on 1 with down neighbor = 1**: No observed data for neighbor_table (1,1) → 0.  

---

## **Glyph g2 (Buttons A, C, G)**

### **Rule**  
When a **g2** cell is clicked:  
- **Always flip the clicked cell only**, regardless of its original value (0 or 1).  

### **Evidence**  
- **Consistent Observations**:  
  - Clicking **A (g2, 1)** flipped **A** only.  
  - Clicking **C (g2, 0)** flipped **C** only.  
  - Re-clicking **G (g2, 1)** flipped **G** only.  
- **Conflicting Observations**:  
  - In **H13**, clicking **G (g2, 0)** flipped **A** (up neighbor), suggesting conditional neighbor effects.  

### **Application**  
1. Click any **g2** cell.  
2. **Flip the clicked cell only** (0 ↔ 1).  
3. **No neighbor changes**.  

### **Unresolved Cases**  
- **g2 clicked on 0**: Conflicting evidence (e.g., **H13** suggests possible neighbor effects).  

---

## **Glyph g3 (Buttons D, E, I)**

### **Rule**  
When a **g3** cell is clicked:  
- **If the original value is 1**: Flip the **clicked cell** and its **right neighbor** (if within bounds).  
- **If the original value is 0**: **Unknown behavior** (no observed data).  

### **Evidence**  
- **Consistent Observations**:  
  - Clicking **E (g3, 1)** flipped **E** and **F** (right neighbor).  
  - Clicking **D (g3, 1)** flipped **D** and **E** (right neighbor).  
- **Conflicting Observations**:  
  - In **H16**, clicking **I (g3, 0)** had no effect, while others suggest flipping self only.  

### **Application**  
1. Identify the clicked **g3** cell and its original value.  
2. If **1**: Flip the cell and its **right neighbor** (same row, column+1).  
3. If **0**: **No rule confirmed** (apply only if additional data is available).  
4. **Clip at boundaries** (e.g., no effect if right neighbor is out of bounds).  

### **Unresolved Cases**  
- **g3 clicked on 0**: No observed data to confirm behavior.  
- **g3 clicked on 1 with right neighbor = 1**: No observed data for neighbor_table (1,1) → 0.  

---

## **Application Procedure**  
1. **Identify the clicked cell's glyph** (g1, g2, g3).  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the corresponding rule** for the glyph:  
   - **g1**: Flip self and down neighbor (if 1); flip self only (if 0).  
   - **g2**: Flip self only (regardless of value).  
   - **g3**: Flip self and right neighbor (if 1); unknown for 0.  
4. **Use the original board state** for all updates (apply changes simultaneously).  
5. **Clip at board boundaries** (e.g., no effect for edge cells).  
6. **Do not trigger chained clicks** (e.g., avoid applying rules to cells modified by the same click).  

---

## **Unresolved Cases Summary**  
- **g1**: Flipping left/down-right neighbors when clicked on 0 (e.g., **H17**).  
- **g2**: Possible neighbor effects when clicked on 0 (e.g., **H13**).  
- **g3**: Behavior when clicked on 0 (no observed data).  

**Trajectory Citations**: H01–H20 (conflicting and supporting observations).  

--- 

**Note**: This skill combines the most consistent rules across sources while explicitly noting unresolved cases for accurate decision-making.