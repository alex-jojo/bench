

# Skill for Instance P09

## **Application Procedure**

1. **Identify the glyph** of the clicked cell.
2. **Check the original value** (0 or 1) of the clicked cell.
3. **Apply the corresponding rule** for the glyph and value, using the original board state and clipping changes at boundaries.
4. **Update all cells simultaneously** (no chained clicks).

---

## **Glyph-Specific Rules**

### **Glyph g1 (buttons D, E, I)**

#### **Confirmed Rules:**
- **If clicked cell is 0:**  
  - Flip the **clicked cell** and its **right neighbor** (if within bounds).  
  - **Example:** Clicking E (0) flips E and F; clicking D (0) flips D and E.  

- **If clicked cell is 1:**  
  - **Most sources** indicate flipping the **clicked cell** and its **right neighbor** (if within bounds).  
  - **Some sources** suggest flipping the **clicked cell** and its **down neighbor** (if within bounds) when 1.  
  - **Uncertainty:** Inconsistent evidence (e.g., H01 says only self; H02 says self, right, and down).  

#### **Unresolved Cases:**
- Behavior when **clicked cell is 1** (e.g., whether to flip only self, right, or down).  
- Position-dependent behavior (e.g., H09 suggests right vs. down based on cell location).

---

### **Glyph g2 (buttons A, C, F)**

#### **Confirmed Rules:**
- **If clicked cell is 0:**  
  - Flip the **clicked cell** and its **left neighbor** (if within bounds).  
  - **Example:** Clicking C (0) flips C and B; clicking A (0) flips only A.  
  - **Some sources** also mention flipping the **up neighbor** (if within bounds), but this is **unconfirmed** (e.g., H05, H20).  

- **If clicked cell is 1:**  
  - **Most sources** indicate flipping only the **clicked cell**.  
  - **Some sources** suggest flipping the **clicked cell** and its **left neighbor** (if within bounds).  

#### **Unresolved Cases:**
- Behavior when **clicked cell is 1** (e.g., whether to flip only self or self + left).  
- Whether **up neighbor** is affected when clicked cell is 0 (e.g., H05, H20).

---

### **Glyph g3 (buttons B, G, H)**

#### **Confirmed Rules:**
- **Always flip the clicked cell** regardless of its original value (0 or 1).  
- **Example:** Clicking B (0) or G (1) flips only the clicked cell.  

#### **Unresolved Cases:**
- **Some sources** (e.g., H02, H19) suggest flipping the **down neighbor** when the clicked cell is 0.  
- No data exists for **clicked cell value 1** affecting neighbors.

---

## **Unresolved Cases Summary**

1. **g1 (1):** Inconsistent behavior—flip only self, right, or down?  
2. **g2 (0):** Does flipping include up neighbor?  
3. **g2 (1):** Flip only self or self + left?  
4. **g3 (1):** No evidence of neighbor effects.  
5. **g3 (0):** Some sources suggest flipping down neighbor (unconfirmed).  

---

## **Implementation Notes**

- **Boundary Clipping:**  
  - No effect for out-of-bounds neighbors (e.g., column 3 has no right neighbor; row 1 has no up neighbor).  
- **Original State:**  
  - All changes are applied using the original board state (not updated during the process).  
- **No Chained Clicks:**  
  - Rules apply independently of the goal or remaining clicks.  

---

## **Supporting Evidence**

- **g1:** H01, H02, H05, H17, H19.  
- **g2:** H01, H05, H09, H15, H17, H20.  
- **g3:** H01, H03, H15, H16, H18.  

This skill synthesizes the most consistent rules from the provided sources while explicitly noting unresolved conflicts and uncertainties.