

# Skill for Instance P08

## **Glyph Rules and Application**

### **Glyph g1**
**Rule:**  
- When a **g1** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0).  
- **No neighbor changes** are observed in most trajectories (e.g., H03, H04, H05, H13, H14, H19, H20).  
- **Uncertainty**: Some sources (H01, H07, H12) suggest that clicking a **g1** cell with value **0** may affect the **down neighbor**. However, this is **not consistently observed** and remains **unresolved**.  

**Application:**  
1. Click the **g1** cell.  
2. Toggle its value (0 → 1 or 1 → 0).  
3. **Do not modify neighbors** unless explicitly confirmed (e.g., if down neighbor exists and value is 0).  

---

### **Glyph g2**
**Rule:**  
- When a **g2** cell is clicked, it **flips its own value** (0 → 1 or 1 → 0).  
- **No neighbor changes** are observed in most trajectories (e.g., H03, H04, H05, H13, H14, H19, H20).  
- **Uncertainty**: Some sources (H01, H07) suggest that clicking a **g2** cell with value **0** may affect the **left neighbor**. However, this is **not consistently observed** and remains **unresolved**.  

**Application:**  
1. Click the **g2** cell.  
2. Toggle its value (0 → 1 or 1 → 0).  
3. **Do not modify neighbors** unless explicitly confirmed (e.g., if left neighbor exists and value is 0).  

---

### **Glyph g3**
**Rule:**  
- When a **g3** cell is clicked:  
  - **If the cell is 1**, it **flips itself** and its **right neighbor** (if within bounds).  
  - **If the cell is 0**, the effect is **unknown** (no consistent observations).  
- **Evidence**:  
  - Clicking **H** (g3, 1) flips **H** and **I** (H08, H12, H18).  
  - Clicking **F** (g3, 0) flips only **F** (H08, H12).  
- **Uncertainty**: Behavior when **g3** is clicked on **0** is **untested**.  

**Application:**  
1. Click the **g3** cell.  
2. If the cell is **1**, flip it and its **right neighbor** (if within bounds).  
3. If the cell is **0**, **do not modify** the board (behavior is unknown).  

---

## **Application Procedure**
1. **Identify the glyph** of the clicked cell using the layout.  
2. **Check the original value** of the clicked cell (0 or 1).  
3. **Apply the rule** for the glyph:  
   - **g1** and **g2**: Toggle the clicked cell’s value.  
   - **g3**: Toggle the clicked cell and its right neighbor (if value is 1).  
4. **Clip changes** at board boundaries (ignore out-of-bounds neighbors).  
5. **Apply changes simultaneously** using the **original board state** before the click.  
6. **Do not trigger chained clicks** or neighbor interactions unless explicitly confirmed.  

---

## **Unresolved Cases**
- **g1 and g2**: Neighbor effects (e.g., down for g1, left for g2) are **unconfirmed** based on conflicting evidence.  
- **g3**: Behavior when clicked on **0** is **unknown**.  
- **All rules** apply **independently of the goal** and **remaining clicks**.  

---

## **Notes**
- **g1, g2, and g3** each have **distinct rules** based on their glyph.  
- **g3** is the only glyph with **value-dependent neighbor interactions** (right neighbor when value is 1).  
- **g1 and g2** behavior is **mostly self-flip**, but **neighbor effects** for specific values remain **unresolved**.  

**Trajectory Evidence**: H01–H20 (steps 1–8).  
**Unresolved Cases**: Neighbor effects for g1/g2, g3 on 0.