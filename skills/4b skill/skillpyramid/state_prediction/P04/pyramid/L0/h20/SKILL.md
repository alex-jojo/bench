---
name: state-prediction-p04-h20
description: |
  Skill Output
---

### Skill Output

#### **Rules for Glyphs g1, g2, g3**

**Glyph g1:**
- **When clicked cell is 0**:  
  - The clicked cell **flips** (0 → 1).  
  - No neighbors are affected.  
- **When clicked cell is 1**:  
  - The clicked cell **remains unchanged** (1 → 1).  
  - No neighbors are affected.  

**Glyph g2:**
- **When clicked cell is 0 or 1**:  
  - The clicked cell **flips** (0 → 1 or 1 → 0).  
  - No neighbors are affected.  

**Glyph g3:**
- **When clicked cell is 1**:  
  - The clicked cell **flips** (1 → 0).  
  - The **left neighbor** (e.g., D when clicking E) is **flipped** if it was 1 (1 → 0).  
  - The **down neighbor** (e.g., H when clicking E) remains unchanged.  
  - Other neighbors (e.g., right, up) are unaffected.  

---

#### **Application Procedure**

1. **Identify the glyph** of the clicked cell (g1, g2, or g3).  
2. **Check the current state** of the clicked cell (0 or 1).  
3. **Apply the rule** based on the glyph and the clicked cell's state:  
   - **g1**:  
     - If clicked cell is 0 → flip it.  
     - If clicked cell is 1 → no change.  
   - **g2**:  
     - Flip the clicked cell regardless of its state.  
   - **g3**:  
     - Flip the clicked cell if it is 1.  
     - If the left neighbor exists and was 1, flip it to 0.  
     - Down neighbor remains unchanged.  
4. **Apply changes simultaneously** using the original board state.  
5. **Clip at boundaries** and ignore out-of-bounds neighbors.  

---

#### **Supported Rules and Uncertainties**

- **g1** rules are confirmed by steps where clicking D (g1, 0) flipped it and clicking D (g1, 1) left it unchanged.  
- **g2** rules are confirmed by steps where clicking F (g2, 1) flipped it and clicking B (g2, 0) flipped it.  
- **g3** rules are inferred from the third step (clicking E, g3, 1) flipping E and D, but **uncertain** for other neighbors (e.g., H).  

**Unresolved Cases**:  
- The exact neighbor behavior for g3 when clicked is 1 is not fully determined due to inconsistent outcomes in different positions.  
- The rule for g1 when clicked is 1 is based on a single observation (step 5), which may not generalize.  

This skill applies to the given instance and assumes the rules hold for other boards and goals.
