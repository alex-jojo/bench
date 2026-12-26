

### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **Glyph g1 (Buttons D, E, I)**
- **When clicked on 0**:  
  - Flip the **clicked cell** (0 → 1).  
  - Flip the **right neighbor** (regardless of its value).  
  - *Example*: In H03, clicking I (0) flipped only I (0→1) because it had no right neighbor.  
- **When clicked on 1**:  
  - Flip the **clicked cell** (1 → 0).  
  - For **right and down neighbors**:  
    - If the neighbor was **1**, flip it (1 → 0).  
    - If the neighbor was **0**, leave it unchanged.  
  - *Example*: In H02, clicking D (1) flipped D (1→0), E (1→0), and G (1→0). In H08, clicking D (1) flipped D (1→0) and G (1→0), but E (0) remained unchanged.  

#### **Glyph g2 (Buttons A, C, F)**
- **When clicked on 0**:  
  - Flip the **clicked cell** (0 → 1).  
  - Flip the **left neighbor** (regardless of its value).  
  - *Example*: In H04, clicking C (0) flipped C (0→1) and B (0→1).  
- **When clicked on 1**:  
  - Flip the **clicked cell** (1 → 0).  
  - Flip the **up and left neighbors** (if they exist).  
  - *Example*: In H03, clicking F (1) flipped F (1→0), C (0→1), and E (0→1). In H06, clicking A (1) flipped only A (1→0) because it had no up or left neighbors.  

#### **Glyph g3 (Buttons B, G, H)**
- **When clicked**:  
  - Always flip the **clicked cell** (0 → 1 or 1 → 0).  
  - No other cells are affected.  
  - *Example*: In H02, clicking B (1) flipped only B (1→0). In H05, clicking G (0) flipped only G (0→1).  
  - *Note*: One trajectory (H06) showed no change when clicking H (1), which may be an exception or data inconsistency.  

---

### **Application Procedure**
1. **Identify the clicked button's glyph** (g1, g2, or g3) and its **original value** (0 or 1).  
2. **Apply the corresponding rule**:  
   - For **g1**:  
     - If original value is **0**, flip self and right neighbor.  
     - If original value is **1**, flip self, and flip right/down neighbors only if they were **1**.  
   - For **g2**:  
     - If original value is **0**, flip self and left neighbor.  
     - If original value is **1**, flip self, up, and left neighbors.  
   - For **g3**:  
     - Flip only the clicked cell (regardless of its value).  
3. **Clip changes at board boundaries** (e.g., no effect for cells at edges with no neighbors).  
4. **Update the board simultaneously** using the original state for all calculations.  

---

### **Supporting Evidence**
- **g1**: H02, H05, H08, H03 (flips self and neighbors based on value).  
- **g2**: H03, H04, H06, H05 (flips self and left/up neighbors based on value).  
- **g3**: H01, H02, H03, H05 (always flips self).  

**Uncertainty**: The H06 step 3 case for g3 (no flip) may indicate a rule exception or data inconsistency. Further observations are needed to confirm.