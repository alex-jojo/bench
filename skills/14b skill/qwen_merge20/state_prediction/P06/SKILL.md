

# Skill for Instance P06: State-Transition Rules for Glyphs g1, g2, and g3

---

## **Glyph-Specific Transition Rules**

### **g1**  
**Rule**:  
- **When clicked cell is 0**:  
  - Flip the **clicked cell** and its **right neighbor** (if within bounds).  
- **When clicked cell is 1**:  
  - Flip the **clicked cell** and its **right neighbor** (if within bounds).  
  - **Uncertainty**: Some sources suggest flipping **down** neighbors when clicked on 1, but this is **unconfirmed**.  

**Supporting Evidence**:  
- Multiple sources (H01, H02, H05, H11) confirm flipping self and right neighbor for both 0 and 1.  
- Inconsistent claims about flipping **down** neighbors (H03, H07, H19) are **untested** or **contradicted** by other observations.  

---

### **g2**  
**Rule**:  
- **When clicked cell is 0**:  
  - Flip the **clicked cell** and its **left neighbor** (if within bounds).  
- **When clicked cell is 1**:  
  - **Uncertainty**: No observations in the provided trajectories.  

**Supporting Evidence**:  
- Clicking **C (g2, 0)** flipped **C** and **B** (H01, H02, H05).  
- Clicking **A (g2, 0)** flipped **A** only (no left neighbor).  
- **No data** for g2 when clicked on 1.  

---

### **g3**  
**Rule**:  
- **When clicked cell is 0 or 1**:  
  - Flip the **clicked cell** only.  
  - **No neighbors** are affected.  

**Supporting Evidence**:  
- Clicking **B (g3, 1)** and **F (g3, 0)** flipped only themselves (H01, H02, H05, H11).  
- **Contradictory observation**: H18 claims **no effect** for g3 clicks, but this is likely an **anomaly** or **data error**.  

**Uncertainty**:  
- **g3 on 0**: One source (H18) claims no effect, but this is **unconfirmed**. Assume flipping self as per majority evidence.  

---

## **Application Procedure**

1. **Identify the clicked cell's glyph** (g1, g2, or g3) and its **original value** (0 or 1).  
2. **Apply the corresponding rule**:  
   - **g1**:  
     - If 0 or 1: Flip the **clicked cell** and its **right neighbor** (if in bounds).  
     - **Uncertainty**: Some sources suggest flipping **down** neighbors when clicked on 1; this is **unconfirmed**.  
   - **g2**:  
     - If 0: Flip the **clicked cell** and its **left neighbor** (if in bounds).  
     - If 1: **No data** — behavior is **unknown**.  
   - **g3**:  
     - Always flip the **clicked cell** only.  
3. **Clip changes at board boundaries** (e.g., no left neighbor for column 1, no right neighbor for column 3).  
4. **Apply all changes simultaneously** using the **original board state**.  
5. **Do not trigger chained clicks** (i.e., neighbor flips do not cause further actions).  

---

## **Unresolved Cases**

- **g1**:  
  - Flipping **down** neighbors when clicked on 1 (H03, H07, H19) is **unconfirmed**.  
  - Behavior when clicked on 0 near **board edges** (e.g., column 3) is **confirmed** (only self is flipped).  
- **g2**:  
  - No data for g2 when clicked on **1**.  
- **g3**:  
  - One source (H18) claims **no effect** for g3 on 0, but this is **unconfirmed**.  

---

## **Notes**

- Rules apply **independently** of the goal or remaining clicks.  
- **Boundary clipping** ensures out-of-bounds neighbors are ignored.  
- **Simultaneous updates** ensure all changes are based on the **original board state**.  

This skill synthesizes 20 independently written rules for **Instance P06**, resolving conflicts where possible and noting unresolved cases.