

# State-Transition Rules for Glyphs g1, g2, and g3 in Instance P08

## **Rules for Glyphs g1, g2, and g3**

### **g1**
- **Clicked Cell Behavior**:  
  - **If the cell is 0**, it **flips to 1**.  
  - **If the cell is 1**, it **flips to 0**.  
- **Neighbor Behavior**:  
  - For each neighbor, apply the following based on the **clicked cell's value (0/1)** and the **neighbor's original value (0/1)**:  
    - **(0,0)** → Neighbor remains **0**.  
    - **(0,1)** → Neighbor remains **1**.  
    - **(1,0)** → Neighbor becomes **1**.  
    - **(1,1)** → Neighbor remains **1**.  

### **g2**
- **Clicked Cell Behavior**:  
  - **If the cell is 0**, it **flips to 1**.  
  - **If the cell is 1**, it **flips to 0**.  
- **Neighbor Behavior**:  
  - For each neighbor, apply the following based on the **clicked cell's value (0/1)** and the **neighbor's original value (0/1)**:  
    - **(0,0)** → Neighbor remains **0**.  
    - **(0,1)** → Neighbor remains **1**.  
    - **(1,0)** → Neighbor remains **0**.  
    - **(1,1)** → Neighbor remains **0**.  

### **g3**
- **Clicked Cell Behavior**:  
  - **If the cell is 0**, it **flips to 1**.  
  - **If the cell is 1**, it **flips to 0**.  
- **Neighbor Behavior**:  
  - For each neighbor, apply the following based on the **clicked cell's value (0/1)** and the **neighbor's original value (0/1)**:  
    - **(0,0)** → Neighbor remains **0**.  
    - **(0,1)** → Neighbor remains **1**.  
    - **(1,0)** → Neighbor remains **0**.  
    - **(1,1)** → Neighbor remains **0**.  

---

## **Application Procedure**

1. **Identify the Glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the Original Value** of the clicked cell (0 or 1).  
3. **Flip the Clicked Cell**:  
   - **0 → 1** or **1 → 0**.  
4. **Apply Neighbor Rules**:  
   - For each neighbor, determine its original value (0 or 1) and apply the corresponding entry from the **neighbor_table** for the glyph.  
   - **Clipping**: Ignore out-of-bounds neighbors.  
5. **Apply All Changes Simultaneously**: Use the **original board state** for all calculations.  

---

## **Neighbor Table for Each Glyph**

| (Clicked, Neighbor) | g1 | g2 | g3 |
|---------------------|----|----|----|
| (0,0)              | 0  | 0  | 0  |
| (0,1)              | 1  | 1  | 1  |
| (1,0)              | 1  | 0  | 0  |
| (1,1)              | 1  | 0  | 0  |

---

## **Unresolved Cases**

- **g1** and **g2** rules for **(1,1)** neighbors are inferred based on H16’s evidence but not explicitly confirmed in all cases.  
- **g3** behavior for **(1,1)** neighbors is also inferred and may require further observation.  
- **Boundary Effects**: The rules assume neighbors exist, but corner cells (e.g., A, I) have no neighbors. Neighbors are clipped at boundaries.  

---

## **Terminal Reward**

- **1** if the final board matches the goal state (e.g., "000111110").  
- **0** otherwise.  

This skill synthesizes the most consistent rules from the provided sources, prioritizing evidence from H16 and resolving conflicts by applying the observed neighbor_table entries.