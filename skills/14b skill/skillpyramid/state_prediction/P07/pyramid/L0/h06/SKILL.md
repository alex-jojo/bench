---
name: state-prediction-p07-h06
description: |
  Skill for Instance P07
---

### Skill for Instance P07

#### **Glyph g1**  
**Evidence**: No clicks on g1 (buttons C, G, I) in the provided trajectory.  
**Conclusion**: Insufficient data to determine the rule for g1. The observed transitions do not include any interactions with g1.  

---

#### **Glyph g2**  
**Evidence**:  
- **Step 3**: Clicking H (g2, value=1) flips H to 0. No other changes observed.  
- **Step 4**: Clicking A (g2, value=1) flips A to 0, and also flips B and D to 0.  

**Inferred Rule**:  
When a **g2** cell is clicked and its original value is **1**, it **flips the clicked cell** and **its right and down neighbors** (if within bounds).  
- **Example**: Clicking A (row 1, column 1) affects A (self), B (right), and D (down).  
- **Boundary Clipping**: Neighbors outside the grid are ignored.  

**Application**:  
- Clicking a **g2** cell with value **1** will flip itself and its **right/down** neighbors.  
- If the cell has value **0**, the rule is untested (no evidence in this trajectory).  

---

#### **Glyph g3**  
**Evidence**:  
- **Step 1**: Clicking E (g3, value=1) flips E to 0. No other changes.  
- **Step 2**: Clicking D (g3, value=0) flips D to 1. No other changes.  

**Inferred Rule**:  
When a **g3** cell is clicked, it **flips the clicked cell** regardless of its original value. **No effect on neighbors**.  

**Application**:  
- Clicking a **g3** cell will always flip the cell itself.  
- Neighbor values remain unchanged.  

---

### **Summary of Rules**  
- **g1**: Unknown (no data in this trajectory).  
- **g2**: Clicking a **g2** cell with value **1** flips the cell and its **right/down** neighbors.  
- **g3**: Clicking a **g3** cell flips the cell itself only.  

**Unresolved Cases**:  
- g1's rule remains undetermined.  
- g2's behavior when clicked on **0** is untested.  
- The discrepancy in step 4 (B and D changes) is explained by the inferred g2 rule affecting right/down neighbors.  

**Trajectory Support**:  
- Trajectory H06 confirms the rules for g2 and g3.  
- g1's rule requires further observations.
