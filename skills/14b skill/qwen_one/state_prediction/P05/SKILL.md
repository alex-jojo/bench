

### Skill for Instance P05

#### Glyph g1 (Buttons B, F, H)
**Rule:**  
- **When clicked on 0:** Flip the clicked cell and its **down** neighbor (if exists).  
- **When clicked on 1:** Flip the clicked cell, its **right** neighbor (if exists), and its **down** neighbor (if exists).  

**Evidence:**  
- **H02 Step 3:** Clicking B (g1=1) flipped B, right (C), and down (E).  
- **H07 Step 6:** Clicking B (g1=1) flipped B, right (C), and down (E).  
- **H01 Step 5:** Clicking F (g1=1) flipped F and down (I).  
- **H07 Step 1:** Clicking F (g1=0) flipped F and down (I).  

**Note:** An exception in H11 Step 1 (clicking B=1 flipped only down neighbor) may indicate boundary conditions or unobserved interactions, but the majority of cases support the rule.

---

#### Glyph g2 (Buttons A, C, G)
**Rule:**  
- **Regardless of value (0 or 1):** Flip **only** the clicked cell.  

**Evidence:**  
- **H01 Step 3:** Clicking C (g2=1) flipped only C.  
- **H05 Step 1:** Clicking A (g2=1) flipped only A.  
- **H03 Step 1:** Clicking A (g2=1) flipped only A.  
- **H02 Step 2:** Clicking C (g2=0) flipped only C.  

---

#### Glyph g3 (Buttons D, E, I)
**Rule:**  
- **When clicked on 0:** Flip **only** the clicked cell.  
- **When clicked on 1:** Flip the clicked cell and its **right** neighbor (if exists).  

**Evidence:**  
- **H01 Step 1:** Clicking E (g3=1) flipped E and right (F).  
- **H04 Step 1:** Clicking E (g3=1) flipped E and right (F).  
- **H02 Step 1:** Clicking I (g3=0) flipped only I.  
- **H06 Step 1:** Clicking D (g3=0) flipped only D.  

---

### Application Procedure  
1. **Identify the glyph** of the clicked cell (A-I).  
2. **Check the clicked cell's value (0 or 1)** from the board state.  
3. **Apply the rule** for that glyph and value:  
   - For **g1**: Flip self and down/right as per the rule.  
   - For **g2**: Flip self only.  
   - For **g3**: Flip self and right (if exists) when value is 1.  
4. **Clip changes at board boundaries** (e.g., no right neighbor for column 3).  
5. **Update all cells simultaneously** using the original state.  

**Uncertainty:** The exception in H11 Step 1 (g1=1 flipped only down) suggests possible edge cases or unobserved interactions. Further data may refine the rule.