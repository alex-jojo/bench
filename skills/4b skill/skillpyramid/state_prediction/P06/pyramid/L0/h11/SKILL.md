---
name: state-prediction-p06-h11
description: |
  Skill: State-Transition Rules for Glyphs g1, g2, g3
---

### Skill: State-Transition Rules for Glyphs g1, g2, g3

#### **g1 Rules**
- **Click on 0**:  
  - The clicked cell flips to **1**.  
  - Its **neighbors D** and **F** flip from **0 to 1** (if they are 0).  
- **Click on 1**:  
  - The clicked cell flips to **0**.  
  - No neighbors are affected.  
**Applicability**:  
- Applies to cells with glyph `g1`.  
- Observed in steps where `E` (g1) was clicked (step 4) and `G` (g1) was clicked (step 7).  
**Unresolved Cases**:  
- The rule for `g1` when clicked on 0 may affect other neighbors (e.g., H) in different configurations, but this is not confirmed by the evidence.

---

#### **g2 Rules**
- **Click on 0**:  
  - The clicked cell flips to **1**.  
  - Its **neighbor B** flips from **1 to 0** (if it is 1).  
- **Click on 1**:  
  - The clicked cell flips to **0**.  
  - Its **neighbor B** remains **0** (if it was 0).  
**Applicability**:  
- Applies to cells with glyph `g2`.  
- Observed in steps where `C` (g2) was clicked (step 2) and `A` (g2) was clicked (step 3).  
**Unresolved Cases**:  
- The rule for `g2` when clicked on 1 may affect other neighbors (e.g., C or E) in different configurations, but this is not confirmed by the evidence.

---

#### **g3 Rules**
- **Click on 0 or 1**:  
  - The clicked cell flips to the opposite value (**0 → 1** or **1 → 0**).  
  - No neighbors are affected.  
**Applicability**:  
- Applies to cells with glyph `g3`.  
- Observed in steps where `B` (g3) was clicked (step 1), `F` (g3) was clicked (step 5), and `D` (g3) was clicked (step 6).  
**Unresolved Cases**:  
- The rule for `g3` may have exceptions for edge cells or specific stencils, but no evidence supports this.

---

### **Application Procedure**
1. **Identify the clicked cell's glyph** (g1, g2, or g3).  
2. **Check the cell's original value** (0 or 1).  
3. **Apply the corresponding rule**:  
   - For **g1**:  
     - If 0 → flip to 1 and flip neighbors D and F.  
     - If 1 → flip to 0 and leave neighbors unchanged.  
   - For **g2**:  
     - If 0 → flip to 1 and flip neighbor B.  
     - If 1 → flip to 0 and leave neighbor B unchanged.  
   - For **g3**:  
     - Flip the cell to the opposite value, with no neighbor changes.  
4. **Update the board simultaneously using the original state**.  
5. **Repeat for subsequent clicks** until the goal is achieved or the click budget is exhausted.  

### **Notes**
- The rules are derived from observed trajectories and may not cover all edge cases (e.g., corner cells or other stencils).  
- The terminal reward is 1 only if the final board matches the goal; otherwise, it is 0.  
- Untested possibilities (e.g., g1 affecting H) remain unresolved due to limited evidence.
