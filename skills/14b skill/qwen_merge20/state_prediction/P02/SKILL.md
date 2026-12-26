

# State-Transition Skill for Instance P02

## **Glyph Rules and Application**

### **Glyph g1**
**Rule:**  
- **If the clicked cell is 1:** Flip the **clicked cell** and its **down neighbor** (cell directly below, if in bounds).  
- **If the clicked cell is 0:** Flip the **clicked cell only** (evidence from H02, H05, H18, H20).  

**Evidence Support:**  
- H05: Clicking F (1) flipped F and I (down).  
- H18: Clicking A (1) flipped A and D (down).  
- H02: Clicking A (0) flipped only A.  

**Uncertainty:**  
- No observed cases for g1 with value 0 in central positions (e.g., F). Assume rule applies universally unless boundary clipping occurs (e.g., bottom row has no down neighbor).  

---

### **Glyph g2**
**Rule:**  
- **Always flip the clicked cell only**, regardless of its original value (0 or 1).  

**Evidence Support:**  
- H05: Clicking E (0) flipped E (0→1).  
- H18: Clicking C (1) flipped C (1→0).  
- H19: No neighbor changes observed for g2.  

**Uncertainty:**  
- No evidence for g2 when clicked on 0 (observed only for 1). Assume rule applies universally.  

---

### **Glyph g3**
**Rule:**  
- **If the clicked cell is 0:** Flip the **clicked cell only**.  
- **If the clicked cell is 1:** Flip the **clicked cell** and its **right neighbor** (if in bounds).  

**Evidence Support:**  
- H01: Clicking B (1) flipped B and C (right).  
- H13: Clicking G (1) flipped G and H (right).  
- H18: Clicking B (1) flipped B and C (right).  

**Uncertainty:**  
- H15 reports a conflicting case (clicking G (1) flipped F, not H), but this may be an error or position-dependent behavior. Assume the majority rule (right neighbor) unless further data contradicts.  

---

## **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the original value** (0 or 1) of the clicked cell.  
3. **Apply the corresponding rule** for the glyph and value:  
   - **g1 (value 1):** Flip the clicked cell and its down neighbor (if in bounds).  
   - **g1 (value 0):** Flip the clicked cell only.  
   - **g2 (any value):** Flip the clicked cell only.  
   - **g3 (value 0):** Flip the clicked cell only.  
   - **g3 (value 1):** Flip the clicked cell and its right neighbor (if in bounds).  
4. **Clip changes at boundaries** (e.g., ignore nonexistent neighbors like down for bottom row, right for last column).  
5. **Apply all changes simultaneously** using the original board state.  

---

## **Unresolved Cases**

- **g1 (value 0):** Limited evidence for central cells (e.g., F). Assume rule applies universally.  
- **g2 (value 0):** No observed cases. Assume rule applies universally (flip self only).  
- **g3 (value 1):** One conflicting observation (H15) where clicking G (1) flipped F instead of H. This may indicate position-dependent behavior or an error in the trajectory.  

---

## **Notes**

- **No neighbor interactions** are triggered by chained clicks or goals.  
- **Boundary clipping** ensures out-of-bounds neighbors are ignored (e.g., right of I or down of I).  
- **Rules are glyph-specific and value-dependent** (0 or 1).  

This skill synthesizes 20 source skills, resolving conflicts by prioritizing consistent observations (e.g., g1 down-flip, g3 right-flip) and noting unresolved edge cases.